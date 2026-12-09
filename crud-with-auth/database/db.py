from contextlib import contextmanager
from typing import Annotated
from dotenv import load_dotenv
import os
from fastapi import Depends
from sqlmodel import Session, create_engine, SQLModel

load_dotenv()

MYSQL_DRIVER = "mysqlconnector"
USERNAME = os.getenv("DB_USERNAME")
PASSWORD = os.getenv("DB_PASSWORD")
HOST = os.getenv("DB_HOST")
DATABASE = os.getenv("DB_NAME")

# mysql+<driver>://<username>:<password>@<host>:<port>/<database>
DB_URL = f"mysql+{MYSQL_DRIVER}://{USERNAME}:{PASSWORD}@{HOST}/{DATABASE}"

engine = create_engine(DB_URL, echo=True)

def create_table():
    SQLModel.metadata.create_all(engine)

@contextmanager
def get_session_context():
    session = Session(engine)

    try:
        yield session
    except:
        session.rollback()
        raise
    finally:
        session.close()


def get_session():
    with get_session_context() as session:
        yield session


SessionDependency = Annotated[Session, Depends(get_session)]