import os
import argparse
from pathlib import Path
import torchvision.datasets as datasets
import torch.utils.data as data
import torchvision.transforms as transforms
from model_normalization import Cifar10Wrapper
from resnet import ResNet50
import torch
from autoattack import AutoAttack


def acc(test_loader, model):
    total = 0
    correct = 0
    for images, labels in test_loader:
        images = images.to(device)
        labels = labels.to(device)
        outputs = model(images)
        _, predicted = torch.max(outputs.data, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()
    accuracy = correct / total
    print("Accuracy before autoattack: " + str(accuracy * 100) + "%")


def robustacc(adv_complete, model, y_test):
    total = 0
    correct = 0
    for i in range(len(adv_complete)):
        images = adv_complete[i]
        images = images.unsqueeze(0).to(device)
        outputs = model(images)
        _, predicted = torch.max(outputs.data, 1)
        total += 1
        correct += (predicted == y_test[i]).sum().item()
    accuracy = correct / total
    print("Accuracy after autoattack: " + str(accuracy * 100) + "%")


def main(args):
    args.norm = args.norm[0].upper() + args.norm[1:]
    # load model
    model = ResNet50(10)
    model.load_state_dict(torch.load(args.fname))
    model = Cifar10Wrapper(model)
    model.cuda()
    model.eval()

    # load data

    item = datasets.CIFAR10(root=args.data_dir, train=False, transform=transforms.ToTensor(), download=True)
    test_loader = data.DataLoader(item, batch_size=args.batch_size, shuffle=False, num_workers=0)

    acc(test_loader, model)

    # create save dir
    if not os.path.exists(args.save_dir):
        os.makedirs(args.save_dir, exist_ok=True)

    adversary = AutoAttack(model, norm=args.norm, eps=args.eps, log_path=args.log_path,
                           version=args.version, verbose=args.verbose)

    l = [x for (x, y) in test_loader]
    x_test = torch.cat(l, 0)  # .numpy
    l = [y for (x, y) in test_loader]
    y_test = torch.cat(l, 0)

    with torch.no_grad():
        if not args.individual:
            adv_complete = adversary.run_standard_evaluation(x_test[:args.n_ex], y_test[:args.n_ex],
                                                             bs=args.batch_size, state_path=args.state_path)

        else:
            # individual version, each attack is run on all test points
            adv_complete = adversary.run_standard_evaluation_individual(x_test[:args.n_ex],
                                                                        y_test[:args.n_ex], bs=args.batch_size)
        robustacc(adv_complete, model, y_test)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--gpu", type=int, required=True)
    parser.add_argument('--fname', type=str, required=True)
    parser.add_argument('--norm', type=str, default='L2')
    parser.add_argument('--eps', type=float, default=0.5)
    parser.add_argument('--batch_size', type=int, default=100)
    parser.add_argument('--n_ex', type=int, default=100)
    parser.add_argument('--individual', action='store_true')
    parser.add_argument('--save_dir', type=str, default='./results')
    parser.add_argument('--log_path', type=str, default='./log_file.txt')
    parser.add_argument('--version', type=str, default='standard')
    parser.add_argument('--state-path', type=Path, default=None)
    parser.add_argument('--data_dir', type=str, default='./data')
    parser.add_argument('--verbose', action="store_true")

    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

    args = parser.parse_args()
    main(args)
