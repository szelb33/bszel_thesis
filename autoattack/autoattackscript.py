from argparse import ArgumentParser
import numpy as np
import tensorflow as tf
from tensorflow import keras
import os
import torch
from autoattack import AutoAttack, utils_tf2


def main(fname, eps, verbose, batch_size, norm, gpu):
    (x_train, y_train), (test_x, test_y) = keras.datasets.mnist.load_data()
    test_x = test_x.astype(np.float32) / 255.0
    test_x = test_x.reshape((test_x.shape[0], 28, 28, 1))

    torch_test_x = torch.from_numpy(np.transpose(test_x, (0, 3, 1, 2))).float().cuda()
    torch_test_y = torch.from_numpy(test_y).long().cuda()

    tf_model = keras.models.load_model(fname)
    model_adapted = utils_tf2.ModelAdapter(tf_model)
    accuracy = np.mean(np.argmax(tf_model.predict(test_x), axis=1) == test_y)

    adversary = AutoAttack(model_adapted, norm=norm, eps=eps, version='standard', is_tf_model=True, verbose=verbose)
    x_adv, y_adv = adversary.run_standard_evaluation(torch_test_x, torch_test_y, bs=batch_size, return_labels=True)
    np_x_adv = np.moveaxis(x_adv.cpu().numpy(), 1, 3)

    robustaccuracy = np.mean(np.argmax(tf_model.predict(np_x_adv), axis=1) == test_y)
    print("Accuracy before autoattack: " + str(accuracy * 100) + "%")
    print("Accuracy after autoattack: " + str(robustaccuracy * 100) + "%")


if __name__ == '__main__':
    parser = ArgumentParser(description='Model evaluation')
    parser.add_argument('--fname', type=str, required=True)
    parser.add_argument('--eps', type=float, required=True)
    parser.add_argument('--batch_size', type=int, default=5000)
    parser.add_argument('--gpu', type=int, required=True)
    parser.add_argument('--verbose', action="store_true")
    parser.add_argument('--norm', type=str, required=True)
    args = parser.parse_args()
    args.norm = args.norm[0].upper() + args.norm[1:]
    if args.gpu is not None:
        os.environ["CUDA_VISIBLE_DEVICES"] = str(args.gpu)
        physical_devices = tf.config.list_physical_devices('GPU')
        tf.config.experimental.set_memory_growth(physical_devices[0], True)
    main(**vars(args))
