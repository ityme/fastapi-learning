# -*- coding: utf-8 -*-
# @Author  : ReidLv
# @File    : manage.py
# @Time：2022 8/22/22 10:16 PM
# @Site：https://github.com/ReidLv
from sqlalchemy.orm import Session

import model
import schema


def get_user(db: Session, user_id: int):
    return db.query(model.User).filter(model.User.id == user_id).first()


def get_users(db: Session, offset: int = 0, limit: int = 10):
    return db.query(model.User).offset(offset).limit(limit).all()


def create_user(db: Session, user: schema.UserCreate):
    fake_hash_pwd = user.pwd + "not really hashed"
    db_user = model.User(email=user.email, hash_pwd=fake_hash_pwd)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
