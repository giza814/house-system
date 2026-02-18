from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    password = Column(String)


class HouseStatus(Base):
    __tablename__ = "house_status"

    id = Column(Integer, primary_key=True, index=True)
    electricity = Column(Boolean, default=False)
    gate = Column(Boolean, default=False)
    windows = Column(Boolean, default=False)
