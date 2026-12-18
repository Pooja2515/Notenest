from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="Pooja1@#123",
    host="localhost",
    port=3306,
    database="notenest_db"
)

engine = create_engine(connection_url, echo=True)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()