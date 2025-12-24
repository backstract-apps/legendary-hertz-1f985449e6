from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_calculations_id(db: Session, id: int):

    query = db.query(models.Calculations)
    query = query.filter(and_(models.Calculations.id == id))

    calculations_one = query.first()

    calculations_one = (
        (
            calculations_one.to_dict()
            if hasattr(calculations_one, "to_dict")
            else vars(calculations_one)
        )
        if calculations_one
        else calculations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calculations_one": calculations_one},
    }
    return res


async def post_calculations(db: Session, raw_data: schemas.PostCalculations):
    user_id: int = raw_data.user_id
    linked_entry_id: int = raw_data.linked_entry_id
    expression_string: str = raw_data.expression_string
    result: float = raw_data.result
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "result": result,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "linked_entry_id": linked_entry_id,
        "expression_string": expression_string,
    }
    new_calculations = models.Calculations(**record_to_be_added)
    db.add(new_calculations)
    db.commit()
    # db.refresh(new_calculations)
    calculations_inserted_record = new_calculations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calculations_inserted_record": calculations_inserted_record},
    }
    return res


async def get_assets(db: Session):

    query = db.query(models.Assets)

    assets_all = query.all()
    assets_all = (
        [new_data.to_dict() for new_data in assets_all] if assets_all else assets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_all": assets_all},
    }
    return res


async def get_scrapbook_entries(db: Session):

    query = db.query(models.ScrapbookEntries)

    scrapbook_entries_all = query.all()
    scrapbook_entries_all = (
        [new_data.to_dict() for new_data in scrapbook_entries_all]
        if scrapbook_entries_all
        else scrapbook_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scrapbook_entries_all": scrapbook_entries_all},
    }
    return res


async def post_scrapbook_entries(db: Session, raw_data: schemas.PostScrapbookEntries):
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    content_data_json: str = raw_data.content_data_json
    thumbnail_url: str = raw_data.thumbnail_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "thumbnail_url": thumbnail_url,
        "content_data_json": content_data_json,
    }
    new_scrapbook_entries = models.ScrapbookEntries(**record_to_be_added)
    db.add(new_scrapbook_entries)
    db.commit()
    # db.refresh(new_scrapbook_entries)
    scrapbook_entries_inserted_record = new_scrapbook_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "scrapbook_entries_inserted_record": scrapbook_entries_inserted_record
        },
    }
    return res


async def put_scrapbook_entries_id(
    db: Session, raw_data: schemas.PutScrapbookEntriesId
):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    content_data_json: str = raw_data.content_data_json
    thumbnail_url: str = raw_data.thumbnail_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ScrapbookEntries)
    query = query.filter(and_(models.ScrapbookEntries.id == id))
    scrapbook_entries_edited_record = query.first()

    if scrapbook_entries_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "thumbnail_url": thumbnail_url,
            "content_data_json": content_data_json,
        }.items():
            setattr(scrapbook_entries_edited_record, key, value)

        db.commit()

        # db.refresh(scrapbook_entries_edited_record)

        scrapbook_entries_edited_record = (
            scrapbook_entries_edited_record.to_dict()
            if hasattr(scrapbook_entries_edited_record, "to_dict")
            else vars(scrapbook_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scrapbook_entries_edited_record": scrapbook_entries_edited_record},
    }
    return res


async def delete_scrapbook_entries_id(db: Session, id: int):

    query = db.query(models.ScrapbookEntries)
    query = query.filter(and_(models.ScrapbookEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        scrapbook_entries_deleted = record_to_delete.to_dict()
    else:
        scrapbook_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scrapbook_entries_deleted": scrapbook_entries_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_assets(db: Session, raw_data: schemas.PostAssets):
    asset_type: str = raw_data.asset_type
    name: str = raw_data.name
    image_url: str = raw_data.image_url
    is_official: int = raw_data.is_official
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "image_url": image_url,
        "asset_type": asset_type,
        "is_official": is_official,
        "created_at_dt": created_at_dt,
    }
    new_assets = models.Assets(**record_to_be_added)
    db.add(new_assets)
    db.commit()
    # db.refresh(new_assets)
    assets_inserted_record = new_assets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_inserted_record": assets_inserted_record},
    }
    return res


async def put_assets_id(db: Session, raw_data: schemas.PutAssetsId):
    id: int = raw_data.id
    asset_type: str = raw_data.asset_type
    name: str = raw_data.name
    image_url: str = raw_data.image_url
    is_official: int = raw_data.is_official
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))
    assets_edited_record = query.first()

    if assets_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "image_url": image_url,
            "asset_type": asset_type,
            "is_official": is_official,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(assets_edited_record, key, value)

        db.commit()

        # db.refresh(assets_edited_record)

        assets_edited_record = (
            assets_edited_record.to_dict()
            if hasattr(assets_edited_record, "to_dict")
            else vars(assets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_edited_record": assets_edited_record},
    }
    return res


async def delete_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assets_deleted = record_to_delete.to_dict()
    else:
        assets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_deleted": assets_deleted},
    }
    return res


async def get_calculations(db: Session):

    query = db.query(models.Calculations)

    calculations_all = query.all()
    calculations_all = (
        [new_data.to_dict() for new_data in calculations_all]
        if calculations_all
        else calculations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calculations_all": calculations_all},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    preferences_json: str = raw_data.preferences_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "preferences_json": preferences_json,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_calculations_id(db: Session, raw_data: schemas.PutCalculationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    linked_entry_id: int = raw_data.linked_entry_id
    expression_string: str = raw_data.expression_string
    result: float = raw_data.result
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Calculations)
    query = query.filter(and_(models.Calculations.id == id))
    calculations_edited_record = query.first()

    if calculations_edited_record:
        for key, value in {
            "id": id,
            "result": result,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "linked_entry_id": linked_entry_id,
            "expression_string": expression_string,
        }.items():
            setattr(calculations_edited_record, key, value)

        db.commit()

        # db.refresh(calculations_edited_record)

        calculations_edited_record = (
            calculations_edited_record.to_dict()
            if hasattr(calculations_edited_record, "to_dict")
            else vars(calculations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calculations_edited_record": calculations_edited_record},
    }
    return res


async def delete_calculations_id(db: Session, id: int):

    query = db.query(models.Calculations)
    query = query.filter(and_(models.Calculations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        calculations_deleted = record_to_delete.to_dict()
    else:
        calculations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calculations_deleted": calculations_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    preferences_json: str = raw_data.preferences_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "username": username,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "preferences_json": preferences_json,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_scrapbook_entries_id(db: Session, id: int):

    query = db.query(models.ScrapbookEntries)
    query = query.filter(and_(models.ScrapbookEntries.id == id))

    scrapbook_entries_one = query.first()

    scrapbook_entries_one = (
        (
            scrapbook_entries_one.to_dict()
            if hasattr(scrapbook_entries_one, "to_dict")
            else vars(scrapbook_entries_one)
        )
        if scrapbook_entries_one
        else scrapbook_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scrapbook_entries_one": scrapbook_entries_one},
    }
    return res


async def get_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    assets_one = query.first()

    assets_one = (
        (assets_one.to_dict() if hasattr(assets_one, "to_dict") else vars(assets_one))
        if assets_one
        else assets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_one": assets_one},
    }
    return res
