# Environment setup
## CPU version
`conda create -n env_name python=3.6`    
`conda activate env_name`  
`conda install tensorflow==2.1`  
`pip install foolbox==3.3.1`

## GPU version
`conda create -n env_name python=3.6`    
`conda activate env_name`   
`conda install tensorflow-gpu==2.1`  
`pip install foolbox==3.3.1`

## Test
`python test.py tensorflow foolbox`  
The output should be:  
`libary_name succeed version`  
`tensorflow True 2.1.0`  
`foolbox True 3.3.1`

Alternatively you can test only tensorflow by the following command:  
`python test.py tensorflow`  
The output should be:  
`libary_name succeed version`  
`tensorflow True 2.1.0`
