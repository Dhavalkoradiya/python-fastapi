from fastapi import FastAPI, HTTPException, Body

app = FastAPI(
    title="FastAPI SIMPLE CURD",
    version="1"
)

TODOS = [
    {"id": 1, "title": "Buy groceries", "is_done": False, "priority": "High"},
    {"id": 2, "title": "Complete assignment", "is_done": True, "priority": "Medium"},
    {"id": 3, "title": "Call the doctor", "is_done": False, "priority": "Low"},
]


# Read (All)	GET	/api/todos	Retrieve a list of all to-do items
@app.get('/api/todos')
def get_all():
    return TODOS

# Read (One)	GET	/api/todos/{id}	Retrieve a single to-do item by ID
@app.get('/api/todos/{id}')
def get_one(id: int):
    for todo in TODOS:
        if todo['id'] == id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


# Create	POST	/api/todos	Create a new to-do item	201 Created
""" schema input
{
  "id": 4,
  "title": "test",
  "done": true,
  "priority": "High"
}
"""
@app.post("/api/todos")
def create_new_todo(todo = Body()):
    TODOS.append(todo)
    return todo


# Update	PUT / PATCH	/api/todos/{id}	Replace (PUT) or partially update (PATCH) an item
@app.put('/api/todos/{id}')
def update_todo(id: int, todo_in = Body()):
    for i, todo in enumerate(TODOS):
        if todo['id'] == id:
            TODOS[i] = todo_in
            return TODOS[i]
    raise HTTPException(status_code=404, detail="Todo not found")

# Delete	DELETE	/api/todos/{id}	Remove a to-do item by ID
@app.delete('/api/todos/{id}')
def delete_todo(id: int):
    for i, todo in enumerate(TODOS):
        if todo['id'] == id:
            return TODOS.pop(i)
    raise HTTPException(status_code=404, detail="Todo not found")


#Additional
# Read (status) GET "/api/todos_status"
@app.get('/api/todos_status')
def todos_status(is_done: bool):
    results = []
    for todo in TODOS:
        if todo["is_done"] == is_done:
            results.append(todo)

    return results