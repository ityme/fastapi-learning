# -*- coding: utf-8 -*-
# @Author  : ReidLv
# @File    : manage.py
# @Time：2022 8/22/22 10:16 PM
# @Site：https://github.com/ReidLv


# 与数据库连接
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Engine = create_engine("mysql+pymysql://reid:wonder@localhost:3306/fast_api_learning?charset=utf8")
SessionLocal = sessionmaker(bind=Engine, autocommit=False, autoflush=False)
Base = declarative_base()
