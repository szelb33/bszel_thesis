header=0;
for m in `ls models/*.h5`; do
for trials in 1 10; do
	for eps in 0.1 0.2 0.3; do
		for steps in 40 100; do
			cmd="python main.py --gpu 0 --batch_size 5000 --trials "$trials" --steps "$steps" --eps "$eps" --norm linf --fname "$m
			if [[ $header == 0 ]]; then
				cmd=$cmd" --header";
				header=1;
			fi
			echo $cmd
		done
	done
done

for trials in 1 10; do
	for eps in 1 1.5 2; do
		for steps in 40 100; do
			echo "python main.py --gpu 0 --batch_size 5000 --trials "$trials" --steps "$steps" --eps "$eps" --norm l2 --fname "$m
		done
	done
done
done

