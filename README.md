# Examples

## Onboarding
1. [OpenVPN](https://github.com/szegedai/examples/blob/master/READMEOpenvpn.md)
2. [Slurm user guide](https://github.com/szegedai/examples/blob/master/slurm/Slurm_Usage.MD)

## Environment setup
Compatibility table

| Name                                                                      | Installation time | Python | Tensorflow | PyTorch | FoolBox |
|---------------------------------------------------------------------------|-------------------|--------|------------|---------|---------|
| [env0](https://github.com/szegedai/examples/tree/master/environment/env0) |       2 min            | 3.6    | 2.1        | N.A.    | 3.3.1   |
| [env1](https://github.com/szegedai/examples/tree/master/environment/env1) |       2 min            | 3.6    | N.A.       | 1.4.0   | 3.3.1   |
| [env2](https://github.com/szegedai/examples/tree/master/environment/env2) |       2 min            | 3.8.5  | 2.4.1      | N.A.    | 3.3.1   |
| [env3](https://github.com/szegedai/examples/tree/master/environment/env3) |       2 min            | 3.8.5  | 2.6.2      | N.A.    | 3.3.1   |

A description of custom environment setup can be found [here](https://github.com/szegedai/examples/tree/master/environment)

## Model training

| Link | Dataset | Model |
|------|----------|-------|
| [link](https://github.com/szegedai/examples/tree/master/training/mnist) | [MNIST](http://yann.lecun.com/exdb/mnist/)    | [madry](https://arxiv.org/abs/1706.06083) |
| [link](https://github.com/szegedai/examples/tree/master/hat) | [CIFAR10](https://www.cs.toronto.edu/~kriz/cifar.html)    | [hat](https://openreview.net/pdf?id=Azh9QBQ4tR7) |
| [link](https://github.com/szegedai/examples/tree/master/ramp) | [CIFAR10](https://www.cs.toronto.edu/~kriz/cifar.html)    | [ramp](https://proceedings.neurips.cc/paper_files/paper/2024/file/4d5ce4a7ebf588834db127965cdb5ccb-Paper-Conference.pdf) |

## Robustness evaluation

| Attack | Link |Library | Dataset | 
|------|----------|----------|--------|
| PGD | [link](https://github.com/szegedai/examples/tree/master/robustness/mnist) | TensorFlow |[MNIST](http://yann.lecun.com/exdb/mnist/)   |
| APGD | [link](https://github.com/szegedai/examples/tree/master/autopgd) | TensorFlow |[MNIST](http://yann.lecun.com/exdb/mnist/)   |
| AutoAttack | [link](https://github.com/szegedai/examples/tree/master/autoattack) | TensorFlow |[MNIST](http://yann.lecun.com/exdb/mnist/) |
| AutoAttack | [link](https://github.com/szegedai/examples/tree/master/autoattackpytorch) | Torch |[CIFAR10](https://www.cs.toronto.edu/~kriz/cifar.html) |

## Defenses
| Link | Dataset |
|------|----------|
| [link](https://github.com/szegedai/examples/tree/master/defenses/mnist) | [MNIST](http://yann.lecun.com/exdb/mnist/)    |
