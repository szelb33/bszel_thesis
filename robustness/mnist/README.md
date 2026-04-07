# Evaluating model robustness on MNIST against a PGD adversary using infinite/L_2 norm
You can pass your own model or download one from [here](https://github.com/szegedai/examples/releases/download/v0.1/SampleCNN_020-0.05.h5).  
`python main.py --fname path_to_model.h5`

## Adjusting evaluation parameters
Note, according to the evaluated model size you need to change some parameters.

For example, when you got `OutOfMemoryException` you might define a smaller batch size such as 100.   
 `python main.py --fname path_to_model.h5 --batch_size 100`  
Alternatively, you can increase the avaiable memory by:  
 `python main.py --fname path_to_model.h5 --memory_limit 10000`  
 Or both...  
In general, the larger the batch_size the faster the evaluation and the more memory required. However, larger models lessly fit into memory, so those needs smaller batch size. 

## Modify attack parameters
You can strengthen the `PGD` adversary by changing certain parameters.
Increasing epsilon from the default `0.1` to `0.3`:  
```
python main.py --fname path_to_model.h5 --eps 0.3
```

You might increase the number of steps from the default `40` to `100`:  
```
python main.py --fname path_to_model.h5 --steps 100
```  

An other way to strengthen your adversary is restarting the attack with multiple random initial point, and evaluate against the worst perturbation.  
```
python main.py --fname path_to_model.h5 --trials 10
```

The attack used in [link](https://arxiv.org/abs/1706.06083) can be applied using the following configuration:  
```
python main.py --fname path_to_model.h5 --trials 50 --eps 0.3 --steps 100
```

You can run different threath models eg. linf(default) or l2 norm:
```
python main.py --fname path_to_model.h5 --norm l2 --eps 1.5
```
Note when you change the norm parameter, you should also define the corresponding epsilon since the norm affects the way how epsilon is measured.

## Large scale evaluation
See the run.sh file for details of evaluation. It assumes the models are stored in a directory named as `models` next to the script.
```
./run.sh
```
It will produce commands that call the main.py script parameterized according to the defined grid in `run.sh`.

## TODO
 * add other adversary e.g. `LinfinityBrendelBethgeAttack` or AutoAttack
