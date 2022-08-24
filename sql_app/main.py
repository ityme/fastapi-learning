# -*- coding: utf-8 -*-
# @Author  : ReidLv
# @File    : manage.py
# @Time：2022 8/22/22 10:17 PM
# @Site：https://github.com/ReidLv
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import model
import schema
from database import Engine, SessionLocal

model.Base.metadata.create_all(bind=Engine)

app = FastAPI()


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/user/{user_id}", response_model=schema.User)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    return user


@app.get("/users/", response_model=list[schema.User])
def get_users(offset: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    users = crud.get_users(db, offset, limit)
    return users
