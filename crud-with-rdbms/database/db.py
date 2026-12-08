from dotenv import load_dotenv
import os
from sqlmodel import Session, create_engine, SQLModel

load_dotenv()

MYSQL_DRIVER = "mysqlconnector"
USERNAME = os.getenv("DB_USERNAME")
PASSWORD = os.getenv("DB_PASSWORD")
HOST = "localhost:3306"
DATABASE = "my_todo_app"

# mysql+<driver>://<username>:<password>@<host>:<port>/<database>
DB_URL = f"mysql+{MYSQL_DRIVER}://{USERNAME}:{PASSWORD}@{HOST}/{DATABASE}"

engine = create_engine(DB_URL, echo=True)

def create_table():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session