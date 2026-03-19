# Task Manager using Docker Compose

This is a simple project where I built a task manager application using Docker Compose.
The main goal of this project is to understand how multiple services work together in a real environment.


## What this project does

* Add a task using API
* View all tasks
* Store data in MongoDB
* Run everything using Docker Compose


## Technologies used

* Python (Flask) – for backend
* MongoDB – for database
* Docker & Docker Compose – to run services together


## Project structure

task-manager-compose/
│
├── backend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── docker-compose.yml
└── README.md


## How to run the project

1. Make sure Docker is installed and running

2. Go to project folder

3. Run this command:

docker compose up --build


## How to test

### Add a task

curl -X POST http://localhost:4000/tasks 
-H "Content-Type: application/json" 
-d '{"title": "Learn Docker Compose"}'

### Get all tasks

curl http://localhost:4000/tasks

## What I learned

* How Docker Compose works
* How multiple containers communicate
* How to connect backend with database
* Basic API creation using Flask

## Future improvements

* Add frontend (UI)
* Add Nginx for routing
* Store data using volumes


