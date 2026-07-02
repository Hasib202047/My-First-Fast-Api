from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):

    __tablename__ = "users_python"

    id = Column(Integer, primary_key=True)

    username = Column(String, unique=True)

    password = Column(String)