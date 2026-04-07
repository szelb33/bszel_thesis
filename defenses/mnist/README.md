# Model training
```
python train.py
```

It will train a convolutional net against a PGD L_inf adversary using 40 steps and eps=0.3.  
Model checkpoints are stored in `saved_models` directory.

PGD L2 adversarial training:
```
python train.py --norm l2 --eps 1.5 --save_dir saved_models_l2
```

1 epoch takes 205s on an RTX 2080 TI gpu. 

# Model training on a multi-gpu system
Training only on `GPU 1`:  
`python train.py --gpu 1`  
Define the size of the allocated memory on the GPU in MB:  
`python train.py --gpu 1 --memory_limit 3000`

# Customization
* Define custom epoch number and batch size  
`python train.py --epoch 50 --batch_size 100`
* or Define custom steps number and eps  
`python train.py --steps 10 --eps 0.1`
* You can switch the data set by implementing the `DataSet` abstract class in [dataset.py](https://github.com/szegedai/examples/blob/master/defenses/mnist/dataset.py)
* You can switch the model by implementing the `Model` abstract class in [models.py](https://github.com/szegedai/examples/blob/master/defenses/mnist/models.py)
* You can switch the loss function or the used metrics in [train.py](https://github.com/szegedai/examples/blob/master/defenses/mnist/train.py)
 
## 'libcusolver' related problem
There was a problem running the defense training with tensorflow-gpu version 2.4.1.
```
Could not load dynamic library 'libcusolver.so.10'; dlerror: libcusolver.so.10: cannot open shared object file: No such file or directory
```
As it turns out, it is tied to the version of CUDA installed on the system, but since I did not have sufficient permissions
to sort it out, I downloaded the latest tensorflow-gpu version to date (2.6.2) and that solved the problem for me.

