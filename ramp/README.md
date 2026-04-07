# RAMP codebase

This section contains the modified version of the [RAMP: Boosting Adversarial Robustness Against Multiple lp Perturbations for Universal Robustness](https://proceedings.neurips.cc/paper_files/paper/2024/file/4d5ce4a7ebf588834db127965cdb5ccb-Paper-Conference.pdf) codebase by Enyi Jiang and Gagandeep Singh. The original codebase link can be found at the beginning of their paper.

This version of the codebase is modified in an attempt to get it more suitable and optimized to run in our computer laboratory.

## Setup

### Requirements

It is recommended to use an environment manager called anaconda, to avoid mismatching package versions, and to better manage your environments.
Follow these next steps IN ORDER to set up the environment. Always wait for the install commands to finish before going to the next step.

#### 1. Create a brand new, empty anaconda environment with the following command:

```
conda create --name ramp python=3.9
```

The lowest version of python this codebase can be ran in is 3.9. You can't go lower because of the used packages, however, you might go higher, though this remains untested. I personally used python 3.9 when I worked with this code.

#### 2. Activate the environment, and install the core packages

```
conda activate ramp
conda install pytorch==1.12.1 torchvision==0.13.1 cudatoolkit=11.3 -c pytorch
```

For these packages, you **MUST** install the version that is right for **YOUR** used video card, the above versions are just examples. In my case I used those versions, because my card had a CUDA version of 11.3. You must check the CUDA version of your video card, and pick according to that. You can check which one is the right version for you [here](https://pytorch.org/get-started/previous-versions/). CUDA versions are backwards compatible.

#### 3. Install the remaining packages

Close your current terminal and open a new one. In the new terminal, when you install a package that requires pytorch or torchvision, your system will know it was installed by conda, therefore when you open another package manager (like pip), it will not download and overwrite the good version of the package with the one in the pip database.

After you have opened a new terminal after the installation, navigate into the ramp folder (if you are not already in it), and run the following command:

```
conda activate ramp
pip install -r requirements.txt
```

This will install the last few packages that the codebase will need.

## First Training

First activate your freshly created environment (if you haven't already) in the terminal you wish to run the training in with the following command:

```
conda activate ramp
```

Then you can freely use any python file you wish, it will run. In the following sections, I'll give you two example commands to train a model with a simpler and a more complicated architecture:

### Training your first PreActResNet18 RAMP model:

Run the following command:

```
python ./RAMP.py --lr-max 0.05  --lr-schedule=static --at_iter 10 --epochs 80 --save_freq 10 --eval_freq 10 --fname SmallRampModel --l_eps Linf_0.00784 --kl --max --final_eval --gp --lbd 5 --seed 0 --source 1 --target 2
```

To train your first preactresnet18 model. This will reproduce the "training from scratch" model described in Table 1 of the RAMP paper, on the left side of said table (with the lower perturbation values). The options are described below in detail:

```
--lr-max: Maximum learning rate. A float value.
--lr-schedule: Learning schedule. Can be (static, piecewise, piecewise-ft, superconverge).
--at_iter: The number of iterations during the Adversarial Training.
--epochs: The number of total training epochs.
--save_freq: At every xth epoch, it will save your model in a file, in the state it was in the said epoch. For example, 10 means every 10th epoch, your model will be saved in a seperate file.
--eval_freq: At every xth epoch, a small autoattack evaluation will run on the current state of the model, and it will print you the robustness values in every norm.
--fname: File name. This will be the name of your model file.
--l_eps: Modifies the epsilon value of a norm. Every norm has a default epsilon value described in RAMP.py. For example, if you want to change Linf norm epsilon value to 2/255 from default, you need to write "Linf_0.00784" here.
--kl: Whether to use KL divergence loss formula, or not.
--max: Whether to use maximum strategy or not.
--final_eval: After the last epoch finishes and your final model will be saved, on your final model there is an option to run a bigger autoattack evaluation, if this option was used this will run that final evaluation.
--gp: Whether to use Gradient Projection, or not.
--lbd: This sets the value of lambda. A float value.
--seed: This sets the seed value. An integer value.
--source: Source norm used in calculating the proposed tradeoff.
--target: Target norm used in calculating the proposed tradeoff.
Source and Target are integer values, they refer to the following: (0 -> Linf, 1 -> L2, 2 -> L1)
```
Expected training time: 15 hour training time (for 80 epochs), + 4 hour evaluation time (if final_eval was used).

### Training your first WideResNet RAMP model:

Run the following command:

```
python RAMP_wide_resnet.py --lr-max 0.1  --lr-schedule=superconverge --at_iter 10 --epochs 30 --save_freq 10 --eval_freq 10 --fname WrnRampModel --kl --max --final_eval --gp --lbd 2 --seed 0 --wide --batch_size 100
```
This will attempt to reproduce the model described in Table 23 of the RAMP paper, with the name "RAMP w trades (ours)". The options are described below:
```
--lr-max: Maximum learning rate. A float value.
--lr-schedule: Learning schedule. Can be (static, piecewise, piecewise-ft, superconverge).
--at_iter: The number of iterations during the Adversarial Training.
--epochs: The number of total training epochs.
--save_freq: At every xth epoch, it will save your model in a file, in the state it was in the said epoch. For example, 10 means every 10th epoch, your model will be saved in a seperate file.
--eval_freq: At every xth epoch, a small autoattack evaluation will run on the current state of the model, and it will print you the robustness values in every norm.
--fname: File name. This will be the name of your model file.
--kl: Whether to use KL divergence loss formula, or not.
--max: Whether to use maximum strategy or not.
--final_eval: After the last epoch finishes and your final model will be saved, on your final model there is an option to run a bigger autoattack evaluation, if this option was used this will run that final evaluation.
--gp: Whether to use Gradient Projection, or not.
--lbd: This sets the value of lambda. A float value.
--wide: Whether to load the WideResNet architecture or not.
--batch_size: Used batch size. (If you run out of memory, it is recommended to decrease this.)
--seed: This sets the seed value. An integer value.
```
Expected training time: 56 hour training time (for 30 epochs), + 30,5 hour evaluation time (if final_eval was used).

Since both of my train examples run with the --final_eval switch, after they finished training they will be automatically evaluated with a standard type autoattack examination. The examination results will be saved into a text file.

The expected robustness results are shown in this table:

<img width="2068" height="107" alt="image" src="https://github.com/user-attachments/assets/62cf6680-6c99-4c87-a7b6-efaf010e7531" />

