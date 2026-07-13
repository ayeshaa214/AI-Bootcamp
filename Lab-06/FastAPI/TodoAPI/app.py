from flask import Flask, request, jsonify

app = Flask(__name__)

todos = []

@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()

    new_todo = {
        "id": len(todos) + 1,
        "title": data["title"],
        "completed": False
    }

    todos.append(new_todo)

    return jsonify(new_todo), 201



# Question 2: Get all tasks
@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos), 200



# Question 3: Get task by ID
@app.route("/todos/<int:id>", methods=["GET"])
def get_todo(id):

    for todo in todos:
        if todo["id"] == id:
            return jsonify(todo), 200

    return jsonify({"message": "Task not found"}), 404


# Question 4: Update task
@app.route("/todos/<int:id>", methods=["PUT"])
def update_todo(id):

    data = request.get_json()

    for todo in todos:
        if todo["id"] == id:

            if "title" in data:
                todo["title"] = data["title"]

            if "completed" in data:
                todo["completed"] = data["completed"]

            return jsonify(todo), 200

    return jsonify({"message": "Task not found"}), 404


# Question 5: Delete task
@app.route("/todos/<int:id>", methods=["DELETE"])
def delete_todo(id):

    for todo in todos:
        if todo["id"] == id:
            todos.remove(todo)

            return jsonify({
                "message": "Task deleted successfully"
            }), 200

    return jsonify({"message": "Task not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)