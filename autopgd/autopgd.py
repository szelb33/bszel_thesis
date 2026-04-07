"""
The script demonstrates a simple example of using ART with Keras. The example train a small model on the MNIST dataset
and creates adversarial examples using the Fast Gradient Sign Method. Here we use the ART classifier to train the model,
it would also be possible to provide a pretrained model to the ART classifier.
The parameters are chosen for reduced computational requirements of the script and not optimised for accuracy.
"""
import os

import tensorflow as tf
tf.compat.v1.disable_eager_execution()
import numpy as np
from argparse import ArgumentParser
from art.attacks.evasion import AutoProjectedGradientDescent
from tensorflow import keras
from art.estimators.classification import KerasClassifier



def main(args):
    (x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()
    x_test = x_test.astype(np.float32)/255.0
    x_test = x_test.reshape((x_test.shape[0], 28, 28, 1))
    model = keras.models.load_model(args.fname)
    classifier = KerasClassifier(model=model, clip_values=(0, 1), use_logits=True)
    predictions = classifier.predict(x_test)
    accuracy = np.sum(np.argmax(predictions, axis=1) == y_test) / len(y_test)
    if args.norm == "l2":
        norm = 2
    elif args.norm == "l1":
        norm = 1
    elif args.norm == "linf":
        norm = "inf"
    else:
        raise Exception("Invalid norm: " + args.norm + "\nValid options: linf, 1, 2")

    attack = AutoProjectedGradientDescent(estimator=classifier, eps=args.eps, batch_size=args.batch_size,
                                          nb_random_init=args.trials, max_iter=args.steps, norm=norm)
    x_test_adv = attack.generate(x=x_test, y=y_test)

    predictions = classifier.predict(x_test_adv)
    robustaccuracy = np.sum(np.argmax(predictions, axis=1) == y_test) / len(y_test)

    print("Accuracy on benign test examples: {}%".format(accuracy * 100))
    print("Accuracy on adversarial test examples: {}%".format(robustaccuracy * 100))


if __name__ == '__main__':
    parser = ArgumentParser(description='Model evaluation')
    parser.add_argument('--fname', type=str, required=True)
    parser.add_argument('--eps', type=float, required=True)
    parser.add_argument('--norm', type=str, required=True)
    parser.add_argument('--batch_size', type=int, default=5000)
    parser.add_argument('--trials', type=int, default=5)
    parser.add_argument('--steps', type=int, default=100)
    parser.add_argument('--gpu', type=int, required=True)
    args = parser.parse_args()
    if args.gpu is not None:
        os.environ["CUDA_VISIBLE_DEVICES"] = str(args.gpu)

        physical_devices = tf.config.list_physical_devices('GPU')
        tf.config.experimental.set_memory_growth(physical_devices[0], True)
    main(args)