# Nvidia-smi

First you will need to download CUDA toolkit from [here](https://developer.nvidia.com/cuda-downloads?).

Remember the place you will install the toolkit, because you will need to change some file name.

## Using nvidia-smi
If you are training a model, and you are not sure, that tensorflow uses your GPU during the training, you can check with nvidia-smi, along with other processes, that your computer is working on.

Open a new terminal, before you start your training and type:
```
nvidia-smi -l
```
The result, should be like this, with some more information:

![alt text](https://github.com/szegedai/examples/blob/master/tools/nvidia_smi/nvidia_smi.png "Nvidia_smi")

You can see in the bottom right cell, that my current GPU usage is 21%, during the training, this should go up.

## Issue fix
After you have installed, and you try to run tensorflow, you may come along with an error like this:
```
Tensorflow GPU Could not load dynamic library 'cusolver64_10.dll'; dlerror: cusolver64_10.dll not found
```
Steps to resolve this issue:

-   Move to C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v11.2\bin
-   Rename file cusolver64_11.dll To cusolver64_10.dll
