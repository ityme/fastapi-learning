# -*- coding: utf-8 -*-
# @Author  : ReidLv
# @File    : manage.py
# @Time：2022 8/22/22 10:17 PM
# @Site：https://github.com/ReidLv
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(50), unique=True, index=True)
    hash_pwd = Column(String(64))
    is_active = Column(Boolean, default=True)

    item = relationship("Item", back_populates="owner")

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Item(Base):
    __tablename__ = "item"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(256), index=True)
    description = Column(String(512), index=True)
    owner_id = Column(Integer, ForeignKey("user.id"))

    owner = relationship("User", back_populates="item")

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
