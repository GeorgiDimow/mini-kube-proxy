FROM python:3.12.16-slim

WORKDIR /code

COPY --chmod=755 script.sh script.sh

COPY ./src ./src

CMD ./script.sh