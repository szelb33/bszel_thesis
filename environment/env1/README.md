# Environment setup
## GPU version  
```
conda create -n env_name python=3.6
conda activate env_name
conda install pytorch==1.4.0 torchvision==0.5.0 -c pytorch  
pip install foolbox==3.3.1
```

## Test
`python test.py torch foolbox`  
The output should be:  
```
libary_name succeed version  
torch True 1.4.0
foolbox True 3.3.1
```
Alternatively you can test only pytorch by the following command:  
`python test.py torch`  
The output should be:  
```
libary_name succeed version  
tensorflow True 1.4.0
```