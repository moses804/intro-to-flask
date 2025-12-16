# app.py
"""
Todo API with Flask
A simple RESTful API for managing todo items with CRUD operations.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage for todos
todos = [
    {"id": 1, "title": "Learn Flask", "completed": False},
    {"id": 2, "title": "Build a REST API", "completed": True},
    {"id": 3, "title": "Document the code", "completed": False}
]

# Helper function to generate the next ID
def get_next_id():
    if not todos:
        return 1
    return max(todo["id"] for todo in todos) + 1

# Helper function to find a todo by ID
def find_todo_by_id(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    return None

# GET /todos - Get all todos
@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos), 200

# GET /todos/<id> - Get one todo
@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    todo = find_todo_by_id(todo_id)
    if todo:
        return jsonify(todo), 200
    return jsonify({"error": "Todo not found"}), 404

# POST /todos - Create a new todo
@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400
    
    new_todo = {
        "id": get_next_id(),
        "title": data["title"],
        "completed": data.get("completed", False)
    }
    
    todos.append(new_todo)
    return jsonify(new_todo), 201

# PUT /todos/<id> - Update a todo
@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo = find_todo_by_id(todo_id)
    if not todo:
        return jsonify({"error": "Todo not found"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    if "title" in data:
        todo["title"] = data["title"]
    if "completed" in data:
        todo["completed"] = data["completed"]
    
    return jsonify(todo), 200

# DELETE /todos/<id> - Delete a todo
@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    original_length = len(todos)
    todos = [todo for todo in todos if todo["id"] != todo_id]
    
    if len(todos) < original_length:
        return jsonify({"message": "Todo deleted successfully"}), 200
    return jsonify({"error": "Todo not found"}), 404

# Root endpoint
@app.route('/')
def index():
    return jsonify({
        "message": "Todo API is running!",
        "endpoints": {
            "GET /todos": "Get all todos",
            "GET /todos/<id>": "Get one todo",
            "POST /todos": "Create a new todo",
            "PUT /todos/<id>": "Update a todo",
            "DELETE /todos/<id>": "Delete a todo"
        }
    }), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)