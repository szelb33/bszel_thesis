# Environment setup

## GPU version
### Package installation
```
conda create -n env_name python=3.8.5
conda activate env_name
pip install tensorflow-gpu==2.6.2
pip install foolbox==3.3.1
```

## Testing
`python test.py tensorflow foolbox`
The output should be:
```
libary_name succeed version
tensorflow True 2.6.2
foolbox True 3.3.1
```
Alternatively you can test only tensorflow by the following command:
`python test.py tensorflow`
The output should be:
```
libary_name succeed version
tensorflow True 2.6.2
```
