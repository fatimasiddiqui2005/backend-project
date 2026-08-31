from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database.connection import Base

class users(Base):
    __tablename__ ="users"

    id = Column(Integer ,primary_key = True , index = True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)

class Profile(Base):
    __tablename__ = "profiles"
 
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    headline = Column(String(200), nullable=False)
    bio = Column(Text, nullable=False)