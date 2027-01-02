FROM python:3.12.16-slim

WORKDIR /code

COPY ./src ./src

# shows logs immediately
ENV PYTHONUNBUFFERED=1 