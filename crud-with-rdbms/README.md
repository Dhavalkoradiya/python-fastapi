# FastAPI Crud with relation database(mysql)

- ORMs and SQLModel
- Create SQLModel Classes
- Connect to Database & Create Table
- Build POST API
- Build GET APIs
- Build PUT API
- Build DELETE API


dependcy 
pip install sqlmodel
pip install python-dotenv
pip install mysql-connector-python

mysql connection string
```mysql+<driver>://<username>:<password>@<host>:<port>/<database>```


dictory struct
models - all table schema details


#### Understanding ```lifespan```
- Code before yield executes when the application starts.
- yield indicates that the application is running.
- Code after yield executes when the application shuts down.