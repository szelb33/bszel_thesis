# SLURM User Guide
This guide provides a step-by-step explanation for submitting and managing jobs using SLURM with Conda environments and shell scripts.

## Conda Environment
A new Conda environment will be created under:
    /shared/anaconda/{username}/.conda/envs

## Script Structure
All Python scripts must be embedded into a shell script for SLURM execution.
You can find example shell scripts in the test folder under your home directory.

## Shell Script Structure
Here is the general structure and requirements of a shell script used in SLURM:
* Job Name
    Set using: ```#SBATCH --job-name=your_job_name```
    Can be anything that helps you identify the job
* Output
    Set using: ```#SBATCH --output=output.log```
    Logs from the script (e.g., print() statements) will be written here
* Error
    Set using ```#SBATCH --error=error.log```
    Warnings or errors during script execution will be written here
* Specify Target Node (Optional)
    Use the --nodelist option if you want to specify the machine to run the job on:
    ```#SBATCH --nodelist={node}```
    This is optional — omit it to let SLURM pick an available node automatically. Other option in terminal: ```sbatch --nodelist={node} {filename.sh}```.

* Source Conda
    Always include the following line to enable Conda:
    ```source /shared/anaconda/anaconda/bin/activate```
* Activate Conda Environment
    Example:
    ```conda activate my_env```
* Run Python Scripts
    Example command:
    ```python script.py```
* Parallel Execution Example (Optional)
    To run multiple Python scripts in parallel within a job:
    ```
    python script1.py &
    python script2.py &
    python another_script.py &
    wait
    ```
    Warning: Be cautious with parallel execution as it can consume a lot of memory.

## Job Scheduling
* Only one job runs per machine at a time.
* Within a job, you can still execute multiple scripts in parallel (see above).

## Useful Commands
```sbatch your_script.sh``` - Submit a job to the queue

```squeue``` - List current jobs (queued and running)

```scancel {job_id}``` - Cancel a job (running or queued)

```sinfo``` - Display node information (available resources, etc.)


## Configuring your Conda environment
Before using or modifying our example shell script (seen below), we advise you to configure your
own Conda environment. By default, there is only one environment called 'base', however, that environment
does not have a default python package.

To create your own, after opening a secure shell terminal, use this command on the login node:
```
conda create -n myenv python=3.9
```
Replace the string 'myenv' with your desired environment name. You can also change the version of the python environment.


## Example Shell Script
```
#!/bin/bash
#SBATCH --job-name=test
#SBATCH --nodelist=deep23
#SBATCH --output=output.log
#SBATCH --error=error.log

source /shared/anaconda/anaconda/bin/activate
conda activate /shared/anaconda/{username}/.conda/envs/{environment}

python test.py
```
