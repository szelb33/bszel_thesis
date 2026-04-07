
# Conda enviroment setup

First you will need to download from [here](https://docs.conda.io/projects/conda/en/latest/user-guide/install/download.html).

After you installed conda you may need to set up the PATH variable, after that you should restart your computer too.


## Create an enviroment
To create an enviroment open the **conda terminal** in the code editor and run the following command:
```
conda create -n myenv
```
> **Note:** If you want to create an environment with a specific version of Python, after you type your enviroment name, type "python=version"
>
>  ``conda create -n myenv python=3.6``
> 
You can replace myenv with your own enviroment name.

Type "y", and this will create the enviroment.

With the following command you can check if your enviroment exist, along with others, if you created more.
```
conda info --envs
```
![alt text](https://github.com/szegedai/examples/blob/master/tools/conda_tut/create_env.gif "Create env gif")


## Activate Enviroment

To activate your enviroment use this command (of course the "myenv" should be the name of the enviroment that you created):
```
conda activate myenv
```
If you were in the "base" enviroment, then it should be changed to your "myenv" name if it was succesful.

![alt text](https://github.com/szegedai/examples/blob/master/tools/conda_tut/activate_env.gif "Activate env gif")

## Install packages

After you've created and activated the enviroment, you can install packages using **conda install** command.

Sometimes you can't install packages with the "conda install" command, like in this example:
```
conda install foolbox==3.3.1
```

![alt text](https://github.com/szegedai/examples/blob/master/tools/conda_tut/conda_error.png)

If you can't install a package using conda, use pip install:
```
pip install foolbox==3.3.1
```
If you don't specify which version you want to install, conda and pip will install the latest version.


## Remove unused packages

**Be careful with this command!!!**

This will remove **every** package that your conda is not using, regardles of your current enviroment, so be **VERY** careful when to use it. 

 (It is just for information, you don't need to use it in this tutorial)
```
conda clean --yes --all
```

## Removing an enviroment

If you wish to remove your envrioment use the following command:
```
conda env remove -n myenv
```
> **Note:** If you are in the enviroment, that you want to remove,  you **NEED** to deactivate it first or activate base.
> 
> ``conda activate base``
> 
This will remove your **entire** enviroment along with the installed packages (inside the enviroment), so be sure if you want to use it.

To check the enviroment if it is removed:
```
conda info --envs
```
![alt text](https://github.com/szegedai/examples/blob/master/tools/conda_tut/remove_env.gif "Remove env gif")
