from database import Base
from sqlalchemy import (Column, Integer, String,
                        Boolean, DateTime, ForeignKey)
from sqlalchemy.orm import relationship
from datetime import datetime


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, autoincrement=True, primary_key=True)
    name = Column(String(64), nullable=False)
    phone_number = Column(String, nullable=False)
    level = Column(String, default="easy")
    reg_date = Column(DateTime, default=datetime.now())


class Result(Base):
    __tablename__ = "results"

    id = Column(Integer, autoincrement=True, primary_key=True)
    uid = Column(Integer, ForeignKey("users.id"))
    correct_answers = Column(Integer, default=0)

    user_fk = relationship("User", lazy="subquery")


class Question(Base):
    __tablename__ = "questions"
    id = Column(Integer, autoincrement=True, primary_key=True)
    question = Column(String, nullable=False)
    v1 = Column(String, nullable=False)
    v2 = Column(String, nullable=False)
    v3 = Column(String)
    v4 = Column(String)
    level = Column(String, default="easy")
    timer = Column(Integer, default=30)
    correct_answer = Column(String, nullable=False)


class UserAnswer(Base):
    __tablename__ = "user_answers"
    id = Column(Integer, autoincrement=True, primary_key=True)
    uid = Column(Integer, ForeignKey("users.id"))
    qid = Column(Integer, ForeignKey("questions.id"))
    uanswer = Column(String, nullable=False)
    correctness = Column(Boolean, default=False)

    user_fk = relationship("User", lazy="subquery")#{}
    question_fk = relationship("Question", lazy="subquery")
