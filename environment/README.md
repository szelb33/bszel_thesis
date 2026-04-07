# Custom Environment setup
## CPU version  
```sh
conda create -n env_name
conda activate env_name
conda install python=3.6
pip install tensorflow==2.2
```

## GPU version  
```sh
conda create -n env_name
conda activate env_name
conda install python=3.6
pip install tensorflow-gpu==2.2
```

## Test
`python test.py tensorflow`
The output should be:
```sh
libary_name succeed version
tensorflow True 2.2.0
```

The compatibility list of the `tensorfflow/tensorflow-gpu`, `cuda` and `python` 
versions can be found [here](https://www.tensorflow.org/install/source#tested_build_configurations).

The compatibility list of the `cuda` and `GPU driver` versions can be found 
[here](https://docs.nvidia.com/deploy/cuda-compatibility/index.html#binary-compatibility)
