from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# Connect to MongoDB (service name will be 'mongo')
client = MongoClient("mongodb://mongo:27017/")
db = client["tasksdb"]
collection = db["tasks"]

# Route 1: Add Task
@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.json
    task = {
        "title": data.get("title")
    }
    collection.insert_one(task)
    return jsonify({"message": "Task added successfully"})

# Route 2: Get All Tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = list(collection.find({}, {"_id": 0}))
    return jsonify(tasks)

# Run app
app.run(host="0.0.0.0", port=4000)
