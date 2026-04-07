# Environment setup

## GPU version
### Package installation
```
conda create -n env_name python=3.8.5
conda activate env_name
pip install tensorflow-gpu==2.4.1
pip install foolbox==3.3.1
```

### Tool installation

If there is a problem running the code install these tools on conda (keep the order):
```
conda install -c anaconda git
conda install -c anaconda cudatoolkit==11.0.221
conda install -c conda-forge cudnn==8.0.5.39
```

## Test
`python test.py tensorflow foolbox`  
The output should be:  
```
libary_name succeed version  
tensorflow True 2.4.1
foolbox True 3.3.1
```
Alternatively you can test only tensorflow by the following command:  
`python test.py tensorflow`  
The output should be:  
```
libary_name succeed version  
tensorflow True 2.4.1
```

## 'cusolver64_10.dll' Issue Fix
```
Tensorflow GPU Could not load dynamic library 'cusolver64_10.dll'; dlerror: cusolver64_10.dll not found
```
Steps to resolve this issue:
* Move to C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v11.2\bin
* Rename file cusolver64_11.dll  To  cusolver64_10.dll 


