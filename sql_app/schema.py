# -*- coding: utf-8 -*-
# @Author  : ReidLv
# @File    : manage.py
# @Time：2022 8/22/22 10:17 PM
# @Site：https://github.com/ReidLv
from pydantic import BaseModel


class ItemBase(BaseModel):
    title: str
    description: str | None = None


class ItemCreate(ItemBase):
    pass


class Item(ItemBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True


class UserBase(BaseModel):
    email: str


class UserCreate(UserBase):
    pwd: str


class User(UserBase):
    id: int
    is_active: bool
    item: list[Item] = []

    class Config:
        orm_mode = True
