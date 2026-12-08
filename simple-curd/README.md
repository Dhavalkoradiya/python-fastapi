## Show simple curd opration with fastapi with python dict

```
TODOS = [
    {"id": 1, "title": "Buy groceries", "done": False, "priority": "High"},
    {"id": 2, "title": "Complete assignment", "done": True, "priority": "Medium"},
    {"id": 3, "title": "Call the doctor", "done": False, "priority": "Low"},
]
```

API Endpoints Overview
------------------------------------------------------------
- CRUD Operation	HTTP Method	Endpoint	Description	Success Status
- Read (All)	GET	/api/todos	Retrieve a list of all to-do items	
- Read (One)	GET	/api/todos/{id}	Retrieve a single to-do item by ID	
- Create	POST	/api/todos	Create a new to-do item	201 Created
- Update	PUT / PATCH	/api/todos/{id}	Replace (PUT) or partially update (PATCH) an item
- Delete	DELETE	/api/todos/{id}	Remove a to-do item by ID
