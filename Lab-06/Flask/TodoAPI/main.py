from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Model for the request body
class Todo(BaseModel):
    title: str

# List to store tasks
todos = []

# POST endpoint to add a new task
@app.post("/todos")
def create_todo(todo: Todo):
    new_todo = {
        "id": len(todos) + 1,
        "title": todo.title,
        "completed": False
    }

    todos.append(new_todo)

    return new_todo

# GET endpoint to retrieve all tasks
@app.get("/todos")
def get_todos():
    return todos

#Retrieve a specific task by its ID
@app.get("/todos/{id}")
def get_todo(id: int):

    for todo in todos:
        if todo["id"] == id:
            return todo

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


#PUT /todos/{id}
@app.put("/todos/{id}")
def update_todo(id: int, todo: Todo):

    for task in todos:

        if task["id"] == id:
            task["title"] = todo.title
            task["completed"] = True

            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

#DELETE /todos/{id}
@app.delete("/todos/{id}")
def delete_todo(id: int):

    for task in todos:

        if task["id"] == id:
            todos.remove(task)

            return {
                "message": "Task deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )