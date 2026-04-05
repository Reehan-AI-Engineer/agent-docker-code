import os 
import sqlmodel
from sqlmodel import Session, SQLModel



database_url = os.environ.get('DATABASE_URL')


SQLALCHEMY_DATABASE_URL = database_url

if SQLALCHEMY_DATABASE_URL == "":
    raise NotImplementedError("DATABASE_URL is not set")

engine = sqlmodel.create_engine(SQLALCHEMY_DATABASE_URL)



def init_db():
    SQLModel.metadata.create_all(bind=engine)

def get_session():
    with Session(engine) as session:
        yield session