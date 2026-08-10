from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/library_db"
engine = create_engine(DATABASE_URL, pool_pre_ping= True)

LocalSession = sessionmaker(autocommit = False,autoflush= False, bind= engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()