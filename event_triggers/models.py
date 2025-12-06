#!/usr/bin/python
# -*- coding: utf-8 -*-
from __future__ import print_function
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, func, Text, Table
from sqlalchemy.orm import backref, relationship
from silvaengine_dynamodb_base.models import BaseModel
from pynamodb.attributes import (
    ListAttribute,
    MapAttribute,
    UnicodeAttribute,
    BooleanAttribute,
    UTCDateTimeAttribute,
    NumberAttribute,
)
import os, pendulum

__author__ = "bl"


class TraitModel(BaseModel):
    class Meta(BaseModel.Meta):
        pass

    created_at = UTCDateTimeAttribute()
    updated_at = UTCDateTimeAttribute()
    updated_by = UnicodeAttribute()


class RelationshipModel(TraitModel):
    class Meta(TraitModel.Meta):
        table_name = "se-relationships"

    relationship_id = UnicodeAttribute(hash_key=True)
    # type: 0 - amdin, 1 - Seller, 2 - team
    type = NumberAttribute(default=0)
    user_id = UnicodeAttribute()
    role_id = UnicodeAttribute()
    group_id = UnicodeAttribute(null=True)
    status = BooleanAttribute(default=True)

Base = declarative_base()

class TeamModel(Base):
    __tablename__ = "teams"
    team_id = Column(Integer, primary_key=True, autoincrement=True)
    seller_id = Column(Integer)
    team_name = Column(String)
    vendor_id = Column(Integer)
    erp_vendor_ref = Column(Integer)
    type = Column(Integer)


class TeamUserModel(Base):
    __tablename__ = "team_users"
    team_user_id = Column(Integer, primary_key=True, autoincrement=True)
    team_id = Column(Integer, ForeignKey("teams.team_id"), primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    team = relationship("TeamModel", backref="user_teams")


class UserModel(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    created_at = Column(
        DateTime, default=pendulum.now(tz="UTC").format("YYYY-MM-DD hh:mm:ss")
    )
    updated_at = Column(
        DateTime, default=pendulum.now(tz="UTC").format("YYYY-MM-DD hh:mm:ss")
    )
    is_active = Column(Integer)
    is_admin = Column(Integer)
    ns_internal_id = Column(Integer)
    lang_code = Column(String)
    first_name = Column(String)
    last_name = Column(String)
    title = Column(String)
    phone = Column(String)
    ext = Column(String)
    locale_code = Column(String)
    seller_id = Column(Integer)
    erp_employee_ref = Column(Integer)
    cognito_user_sub = Column(String)
    source = Column(Integer, default=0)


class SellerModel(Base):
    __tablename__ = "sellers"
    seller_id = Column(Integer, primary_key=True, autoincrement=True)
    active = Column(Integer)
    seller_name = Column(String)
    s_vendor_id = Column(String)
