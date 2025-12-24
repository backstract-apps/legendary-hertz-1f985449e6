from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    preferences_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    preferences_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ScrapbookEntries(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content_data_json: Optional[str]=None
    thumbnail_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadScrapbookEntries(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content_data_json: Optional[str]=None
    thumbnail_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Calculations(BaseModel):
    user_id: Optional[int]=None
    linked_entry_id: Optional[int]=None
    expression_string: Optional[str]=None
    result: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadCalculations(BaseModel):
    user_id: Optional[int]=None
    linked_entry_id: Optional[int]=None
    expression_string: Optional[str]=None
    result: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Assets(BaseModel):
    asset_type: Optional[str]=None
    name: Optional[str]=None
    image_url: Optional[str]=None
    is_official: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadAssets(BaseModel):
    asset_type: Optional[str]=None
    name: Optional[str]=None
    image_url: Optional[str]=None
    is_official: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCalculations(BaseModel):
    user_id: Optional[int]=None
    linked_entry_id: Optional[int]=None
    expression_string: Optional[str]=None
    result: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostScrapbookEntries(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content_data_json: Optional[str]=None
    thumbnail_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutScrapbookEntriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    title: Optional[str]=None
    content_data_json: Optional[str]=None
    thumbnail_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssets(BaseModel):
    asset_type: Optional[str]=None
    name: Optional[str]=None
    image_url: Optional[str]=None
    is_official: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssetsId(BaseModel):
    id: int = Field(...)
    asset_type: Optional[str]=None
    name: Optional[str]=None
    image_url: Optional[str]=None
    is_official: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    preferences_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCalculationsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    linked_entry_id: Optional[int]=None
    expression_string: Optional[str]=None
    result: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    preferences_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCalculationsIdQueryParams(BaseModel):
    """Query parameter validation for get_calculations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteScrapbookEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_scrapbook_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAssetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCalculationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_calculations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetScrapbookEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_scrapbook_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAssetsIdQueryParams(BaseModel):
    """Query parameter validation for get_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
