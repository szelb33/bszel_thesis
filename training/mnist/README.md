# MNIST model training

Model checkpoints are stored in `saved_models` directory.

## Training on gpu
Please replace gpu_id.
```
python train.py --gpu {gpu_id}
```

Training only on `GPU 1`:  
```
python train.py --gpu 1
```  

Define the size of the allocated memory on the GPU in MB:
```
python train.py --gpu 1 --memory_limit 2000
```

1 epoch takes 3s on an RTX 2080 TI gpu.

## Training on CPU(not recommended)
```
python train.py
```

## Customization
* Define custom epoch number and batch size  
`python train.py --epoch 50 --batch_size 25`
* You can switch the data set by implementing the `DataSet` abstract class in [dataset.py](https://github.com/szegedai/examples/blob/master/training/mnist/dataset.py)
* You can switch the model by implementing the `Model` abstract class in [models.py](https://github.com/szegedai/examples/blob/master/training/mnist/models.py)
* You can switch the loss function or the used metrics in [train.py](https://github.com/szegedai/examples/blob/master/training/mnist/train.py)
 
