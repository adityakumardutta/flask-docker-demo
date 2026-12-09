# Flask Docker Demo

A simple Flask web application demonstrating Git,
GitHub and Docker integration.

## Requirements
- Python 3.12
- Flask
- Git
- Docker

## Run Locally
pip install -r requirements.txt
python app.py

## Application Routes
- http://localhost:5000
- http://localhost:5000/about

## Git Commands
git init
git add .
git commit -m "Initial commit"
git push origin main

## Docker Commands
docker build -t flask-demo:v1 .
docker images
docker run -d -p 5000:5000 --name flask-container flask-demo:v1
docker ps
docker logs flask-container
docker stop flask-container
docker rm flask-container