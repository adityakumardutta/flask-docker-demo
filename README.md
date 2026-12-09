# Flask Docker Demo

A simple Flask web application deployed using Docker.

## Requirements
- Python
- Flask
- Git
- Docker

## Run Locally
pip install -r requirements.txt
python app.py

## Docker Commands
docker build -t flask-demo:v1 .
docker run -d -p 5000:5000 flask-demo:v1

## Application URL
http://localhost:5000