# Setting Up the Environment

## Base Configuration
There's an `environment.yml` file located in the base directory of HAT. This file contains all the necessary dependencies and is confirmed to work properly.
To create an environment based on this file, run:\
\
`conda env create -f path/environment.yml`

## Running the code

#### Standard training of a ResNet-18 model on the CIFAR-10 dataset:
`python train.py --data-dir data_dir --log-dir log_dir  --desc std-cifar10  --data cifar10  --model resnet18  --num-std-epochs 50`

This step is crucial as it establishes a baseline model that is trained on clean, non-adversarial examples. In the context of the HAT methodology, this model could serve as the source of "helper" examples later on, as it provides the initial classifications which are then perturbed to create the adversarial examples for the HAT process.

#### Adversarial training with the HAT approach:
`python train.py --data-dir data_dir --log-dir log_dir --desc hat-cifar10 --data cifar10 --model resnet18 --num-adv-epochs 50 --helper-model std-cifar10 --beta 2.5 --gamma 0.5`

Here, you are using the model trained in the first step (std-cifar10) as the helper model. The `--helper-model` argument points to this standard model to generate helper examples. The `--beta` and `--gamma` parameters control the strength and mixture of standard and adversarial training, balancing between accuracy and robustness.

After running the evaluation file (`eval-aa.py`), you should get something like this:
Type of attack - number of attack x samples out of 256 successfully perturbed, (ex, apgd-t - 17/21 - 6 out of 256 successfully perturbed)

"successfully perturbed" means that the attack managed to change the model's prediction to an incorrect one. Therefore, a lower number of successfully perturbed examples suggests that the model is more robust or resilient against that particular adversarial attack.

# Debug
## Failed auto-attack or robustbench installation

In case autoattack or robustbench weren't installed correctly using the `environment.yml` file I recommend installing them this way:\
`pip install git+https://github.com/fra31/auto-attack` \
`pip install git+https://github.com/RobustBench/robustbench`

## Updating PyTorch Import Statements
If you do not have a very old version of PyTorch, any files with an import `from torchvision.models.utils import load_state_dict_from_url` should be changed to `from torch.hub import load_state_dict_from_url`, since in newer versions of torchvision, `load_state_dict_from_url` has been moved to `torch.hub`. This issue is likely to happen in the "Robustness" libraries. If you need to clone Robustness, this is the repository for it:

https://github.com/MadryLab/robustness.git

This command is for standard training of a ResNet-18 model on the CIFAR-10 dataset. This step is crucial as it establishes a baseline model that is trained on clean, non-adversarial examples. In the context of the HAT methodology, this model could serve as the source of "helper" examples later on, as it provides the initial classifications which are then perturbed to create the adversarial examples for the HAT process.

Some of the libraries in the requirements will require Robustness.

## Managing Dependency Conflicts
If you install robustbench, it will install different versions of numpy among others. The order in which you install the dependencies and the libraries may or may not matter in this case. You either install robustbench and then it will overwrite other versions of libraries you have (mainly numpy), or you can reinstall the wanted numpy version after installing robust bench, this depends in person case by case.

If you get errors when you install robust bench that the version cannot be installed or doesn't exist, download the version closest to the one in `requirement.txt`.

### Post-Installation
Refresh the Visual Code window after installing all the requirements.

## GPU Compatibility and PyTorch
The `requirement.txt` includes PyTorch and torchvision versions compatible with Nvidia 700 series GPUs. These versions may not work optimally or at all on newer graphics cards. The most common error you would get is “there is no available kernel”, but it is fine, you can download the necessary version for your setup (the `environment.yml` has a different version and it worked).

The `environment.yml` specifies versions for CUDA 11.4/11.3 compatible with RTX 3000 series GPUs. If you have a different GPU, ensure to match the CUDA version with the compatible PyTorch versions. Some PyTorch versions work across a range of GPUs depending on the code.

### Note
For PyTorch, let's say we want this particular PyTorch version of 1.8.1 and we have CUDA 10.1 (cu101 refers to that FYI, if you have 11.1 change it to cu111 in the code below, it works sometimes):
pip install torch==1.8.0+cu101 torchvision&#61;&#61;0.9.0+cu101 -f https://download.pytorch.org/whl/torch_stable.html




