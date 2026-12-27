FROM python:3.12.16-slim

WORKDIR /code

# COPY requirements.txt .

# RUN pip install -r requirements.txt

COPY . .


CMD ["python", "src/main.py"]