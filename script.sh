#!/bin/bash

python ./src/server.py 127.0.0.1 9991 &

python ./src/server.py 127.0.0.1 9992 &

python ./src/server.py 127.0.0.1 9993 &

python ./src/proxy.py &

sleep 2

pids=()
for _ in {0..5}
do
	python ./src/client.py &
	pids+=($!)
done

wait "${pids[@]}"

exit $?