import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from tqdm import tqdm
import copy

import sys
import os
import glob
import argparse
import time
import random

import robustbench as rb
import data
from autopgd_train import apgd_train, train_clean
import utils
from model_zoo.fast_models import PreActResNet18
import other_utils
import eval as utils_eval


eps_dict = {'cifar10': {'Linf': 8. / 255., 'L2': 0.5, 'L1': 12.},
            'imagenet': {'Linf': 4. / 255., 'L2': 2., 'L1': 255.}}


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model_name', type=str, default='Wong2020Fast')
    parser.add_argument('--batch_size_eval', type=int, default=100, help='batch size for evaluation')
    parser.add_argument('--batch_size', type=int, default=128, help='batch size for training')
    parser.add_argument('--data_dir', type=str, default='./data', help='where to store downloaded datasets')
    parser.add_argument('--model_dir', type=str, default='./models', help='where to store downloaded models')
    parser.add_argument('--save_dir', type=str, default='./trained_models')
    parser.add_argument('--norm_idx', type=int, default=0, help='which one to pretrain: 0 - Linf, 1 - L1, 2 - L2')
    parser.add_argument('--lr-schedule', default='piecewise-ft')
    parser.add_argument('--lr-max', default=.01, type=float)
    parser.add_argument('--epochs', default=20, type=int)
    parser.add_argument('--save_freq', type=int, default=10)
    parser.add_argument('--eval_freq', type=int, default=-1, help='if -1 no evaluation during training')
    parser.add_argument('--act', type=str, default='softplus1')
    parser.add_argument('--finetune_model', action='store_true')
    parser.add_argument('--l_norms', type=str, default='Linf L1 L2', help='norms to use in adversarial training')
    parser.add_argument('--attack', type=str, default='apgd')
    parser.add_argument('--weight_decay', type=float, default=5e-4)
    parser.add_argument('--l_eps', type=str, help='epsilon values for adversarial training wrt each norm (e.g., Linf_0.03137)')
    parser.add_argument('--notes_run', type=str, help='appends a comment to the run name')
    parser.add_argument('--loss', type=str, default='ce')
    parser.add_argument('--l_iters', type=str, help='iterations for each norm in adversarial training (space-separated)')
    parser.add_argument('--seed', type=int, default=0)
    parser.add_argument('--dataset', type=str, default='cifar10')
    parser.add_argument('--at_iter', type=int, help='iteration in adversarial training (used for all norms)')
    parser.add_argument('--n_ex_eval', type=int, default=200)
    parser.add_argument('--n_ex_final', type=int, default=1000)
    parser.add_argument('--n_examples', type=int, default=0)
    parser.add_argument('--final_eval', action='store_true', help='run long evaluation after training')
    parser.add_argument('--fname', type=str, help='store file name')
    parser.add_argument('--pretraining', action='store_true', help='whether to do natural pretraining before adversarial training')
    parser.add_argument('--device', type=str, choices=['cuda', 'cpu'], help='force device (overrides auto-detect)')
    return parser.parse_args()


def main():
    args = parse_args()

    # ---- device selection ----
    if args.device == 'cuda':
        assert torch.cuda.is_available(), 'CUDA requested but not available.'
        torch.cuda.set_device(0)           # force GPU 0
        device = torch.device('cuda:0')
    else:
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

    print(f'Using device: {device}')

    # ---- paths ----
    args.data_dir = os.path.expanduser(args.data_dir)
    os.makedirs(args.data_dir, exist_ok=True)
    args.save_dir = os.path.expanduser(args.save_dir)
    os.makedirs(args.save_dir, exist_ok=True)

    # ---- logging and saving tools ----
    print(args.fname)
    run_dir = f'{args.save_dir}/{args.fname}'
    other_utils.makedir(run_dir)
    for f in glob.glob(f'{run_dir}/*'):
        os.remove(f)
    args.all_norms = ['Linf', 'L2', 'L1']
    args.all_epss = [eps_dict[args.dataset][c] for c in args.all_norms]
    stats = utils.stats_dict(args)
    logger = other_utils.Logger(f'{run_dir}/log_train.txt')
    log_eval_path = f'{run_dir}/log_eval_final.txt'

    # ---- seeding ----
    torch.manual_seed(args.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(args.seed)
    random.seed(args.seed)

    # ---- data ----
    if args.dataset == 'cifar10':
        train_loader, _ = data.load_cifar10_train(args, only_train=True)

        # non-augmented samples for quick eval
        x_train_eval, y_train_eval = data.load_cifar10(
            args.n_ex_eval, args.data_dir, training_set=True, device=device
        )
        x_test_eval, y_test_eval = data.load_cifar10(
            args.n_ex_eval, args.data_dir, device=device
        )
        args.n_cls = 10
    else:
        raise NotImplementedError('Only cifar10 is implemented.')

    print(f'data loaded on {x_test_eval.device}')

    # ---- model ----
    if not args.finetune_model:
        assert args.dataset == 'cifar10'
        model = PreActResNet18(10, activation=args.act).to(device)
        model.eval()
    elif args.model_name.startswith('RB'):
        model = rb.utils.load_model(
            args.model_name.split('_')[1],
            model_dir=args.model_dir,
            dataset=args.dataset,
            threat_model=args.model_name.split('_')[2]
        ).to(device)
        model.eval()
        print(f'{args.model_name} loaded (RB model).')
    elif args.model_name.startswith('pretr'):
        model = utils.load_pretrained_models(args.model_name).to(device)
        model.eval()
        print('pretrained model loaded')
    else:
        # default fallback
        model = PreActResNet18(10, activation=args.act).to(device)
        model.eval()

    # ---- initial clean accuracy ----
    clean_acc = rb.utils.clean_accuracy(model, x_test_eval, y_test_eval, device=device)
    print('initial clean accuracy: {:.2%}'.format(clean_acc))

    # ---- loss ----
    if args.loss == 'ce':
        criterion = nn.CrossEntropyLoss()
    else:
        raise NotImplementedError(f'Unsupported loss: {args.loss}')

    # ---- optimizer ----
    optimizer = optim.SGD(
        utils.get_params_no_decay(args, model),
        lr=1.0,
        momentum=0.9,
        weight_decay=args.weight_decay
    )

    model_nat = copy.deepcopy(model).to(device)
    optimizer_nat = optim.SGD(
        utils.get_params_no_decay(args, model_nat),
        lr=1.0,
        momentum=0.9,
        weight_decay=args.weight_decay
    )

    # ---- LR schedule ----
    lr_schedule = utils.get_lr_schedule(args)

    # ---- norms/eps/iters for training ----
    args.l_norms = args.l_norms.split(' ')
    if args.l_eps is None:
        args.l_eps = [eps_dict[args.dataset][c] for c in args.l_norms]
    else:
        # allow "Linf_0.031373" style
        norm, size = args.l_eps.split('_')[0], float(args.l_eps.split('_')[1])
        eps_dict[args.dataset][norm] = size
        args.l_eps = [eps_dict[args.dataset][c] for c in args.l_norms]

    if args.l_iters is not None:
        args.l_iters = [int(c) for c in args.l_iters.split(' ')]
    else:
        if args.at_iter is None:
            raise ValueError('--at_iter must be set if --l_iters is not provided.')
        args.l_iters = [args.at_iter for _ in args.l_norms]

    print('[train] ' + ', '.join([
        f'{args.l_norms[c]} eps={args.l_eps[c]:.5f} iters={args.l_iters[c]}'
        for c in range(len(args.l_norms))
    ]))

    # ---- eps for evaluation (all_norms order) ----
    for i, norm in enumerate(args.l_norms):
        idx = args.all_norms.index(norm)
        args.all_epss[idx] = args.l_eps[i] + 0.0

    print('[eval] ' + ', '.join([
        f'{args.all_norms[c]} eps={args.all_epss[c]:.5f}'
        for c in range(len(args.all_norms))
    ]))

    model_old = copy.deepcopy(model).to(device)

    # ---- optional natural pretraining ----
    if args.pretraining:
        for i in range(40):
            model_nat, _ = train_clean(args, i, model_nat, train_loader, optimizer_nat, lr_schedule)
        model.load_state_dict(model_nat.state_dict())

    # ---- training loop ----
    for epoch in range(0, args.epochs):
        startt = time.time()
        model_old.load_state_dict(model.state_dict())

        model.train()
        running_loss = 0.0
        running_acc_ep = 0.0

        loss_norms = {k: [0.0, 0] for k in args.l_norms}

        time_prev = time.time()
        with tqdm(train_loader, unit="batch") as tepoch:
            for i, (x_loader, y_loader) in enumerate(tepoch):
                x, y = x_loader.to(device), y_loader.to(device)

                # update lr
                lr = lr_schedule(epoch + (i + 1) / len(train_loader))
                optimizer.param_groups[0].update(lr=lr)

                # adversarial / standard batch
                if args.attack:
                    model.eval()
                    if args.attack == 'apgd':
                        x_tr, acc_tr, _, _, _ = apgd_train(
                            model, x, y,
                            norm=args.l_norms[args.norm_idx],
                            eps=args.l_eps[args.norm_idx],
                            n_iter=args.l_iters[args.norm_idx]
                        )
                        y_tr = y.clone()
                    else:
                        raise NotImplementedError(f'Unsupported attack: {args.attack}')
                    model.train()
                else:
                    x_tr = x.clone()
                    y_tr = y.clone()

                optimizer.zero_grad()

                outputs = model(x_tr)
                loss = criterion(outputs, y_tr)
                loss.backward()
                optimizer.step()

                # stats
                running_loss += loss.item()
                batch_acc = (outputs.argmax(dim=-1) == y_tr).float().mean().item()
                running_acc_ep += batch_acc

                # per-norm loss tracking (optional)
                # loss_norms[args.l_norms[args.norm_idx]][0] += loss.item()
                # loss_norms[args.l_norms[args.norm_idx]][1] += 1

                # logging
                time_iter = time.time() - time_prev
                time_prev = time.time()
                tepoch.set_postfix({
                    'loss': running_loss / (i + 1),
                    'acc': running_acc_ep / (i + 1),
                    'lr': lr
                })

        model.eval()

        # training stats
        stats['loss_train_dets']['clean'][epoch] = running_loss / len(train_loader)

        str_to_log = '[epoch] {} [time] {:.1f} s [train] loss {:.5f}'.format(
            epoch + 1, time.time() - startt, stats['loss_train_dets']['clean'][epoch]
        )

        # periodic robustness eval (APGD 100 iters)
        if (epoch + 1) % args.eval_freq == 0 and args.eval_freq > -1:
            acc_train = utils_eval.eval_norms_fast(
                model, x_train_eval, y_train_eval,
                args.all_norms, args.all_epss, n_iter=100, n_cls=args.n_cls
            )
            acc_test = utils_eval.eval_norms_fast(
                model, x_test_eval, y_test_eval,
                args.all_norms, args.all_epss, n_iter=100, n_cls=args.n_cls
            )
            str_test, str_train = '', ''
            for norm in args.all_norms + ['clean', 'union']:
                stats['rob_acc_test_dets'][norm][epoch] = acc_test[norm]
                stats['rob_acc_train_dets'][norm][epoch] = acc_train[norm]
                str_test += f' {norm} {acc_test[norm]:.1%}'
                str_train += f' {norm} {acc_train[norm]:.1%}'
            str_to_log += '\n'
            str_to_log += f'[eval train]{str_train} [eval test]{str_test}'

        # saving
        if (epoch + 1) % args.save_freq == 0 or (epoch + 1) == args.epochs:
            curr_dict = model.state_dict()
            if getattr(args, 'save_optim', False):
                curr_dict = {'state_dict': model.state_dict(), 'optim': optimizer.state_dict()}
            torch.save(curr_dict, f'{run_dir}/ep_{epoch + 1}.pth')
            torch.save(stats, f'{run_dir}/metrics.pth')

        logger.log(str_to_log)

    # ---- long eval ----
    if args.final_eval:
        x, y = data.load_cifar10(args.n_ex_final, data_dir=args.data_dir, device='cpu')
        l_x_adv, stats['final_acc_dets'] = utils_eval.eval_norms(
            model, x, y,
            l_norms=args.all_norms, l_epss=args.all_epss,
            bs=args.batch_size_eval, log_path=log_eval_path
        )
        torch.save(stats, f'{run_dir}/metrics.pth')
        for norm, eps, v in zip(args.l_norms, args.l_eps, l_x_adv):
            torch.save(v, f'{run_dir}/eval_final_{norm}_1_{args.n_ex_final}_eps_{eps:.5f}.pth')


if __name__ == '__main__':
    main()
