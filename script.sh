#!/bin/bash

python ./src/echo_server.py &

python ./src/echo_client.py &

wait -n

exit $?