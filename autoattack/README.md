# Evaluating model robustness on MNIST using AutoAttack
You can pass your own model or download one from [here](https://github.com/szegedai/examples/releases).
You will also have to specify the GPU for the script to use, using the `gpu` flag.
```
python main.py --fname path_to_model.h5 --eps 0.1 --norm linf --gpu 0
```

## Adjusting evaluation parameters
Note, according to the evaluated model size you need to change some parameters.

For example, when you got `OutOfMemoryException` you might define a smaller batch size such as 100.   
 `python main.py ---fname path_to_model.h5 --eps 0.1 --norm linf --batch_size 100 --gpu 0`

In general, the larger the batch_size the faster the evaluation and the more memory required. However, larger models lessly fit into memory, so those needs smaller batch size. 

## Modify attack parameters
You can strengthen the `AutoAttack` adversary by changing certain parameters.
Increasing epsilon from the default `0.1` to `0.3`:
```
python main.py --fname path_to_model.h5 --norm linf --eps 0.3 --gpu 0
```

You can increase the number of steps using the `steps` parameter:  
```
python main.py --fname path_to_model.h5 --norm linf --eps 0.3 --steps 150 --gpu 0
```

You can run different threat models using the `norm` parameter. Valid arguments: `l1`, `l2`, `linf`
```
python main.py --fname path_to_model.h5 --norm l2 --eps 1.5 --gpu 0
```
Note when you change the norm parameter, you should also define the corresponding epsilon since the norm affects the way how epsilon is measured.

You can enable "verbose mode" which gives you additional information (like the robustness of the model after each attack performed by autoattack) using the `verbose` flag
```
python main.py --fname path_to_model.h5 --norm linf --eps 0.3 --gpu 0 --verbose
```
Without this, you will only get a short summary stating the accuracy before and after the attack.