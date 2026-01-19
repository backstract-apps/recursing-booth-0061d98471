from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: str
    email: str


class ReadUsers(BaseModel):
    name: str
    email: str
    class Config:
        from_attributes = True


class ItemsSold(BaseModel):
    quantity: int
    price_per_item: int
    price: Optional[float]=None


class ReadItemsSold(BaseModel):
    quantity: int
    price_per_item: int
    price: Optional[float]=None
    class Config:
        from_attributes = True




class PatchBnmm(BaseModel):
    r1: str = Field(..., max_length=100)
    r2: Any = Field(...)
    r3: bool = Field(...)

    class Config:
        from_attributes = True



class PostCvbnnn(BaseModel):
    sotoring: str = Field(..., max_length=100)
    intoring: Any = Field(...)
    botoring: bool = Field(...)

    class Config:
        from_attributes = True



class PutKjhgfdxz(BaseModel):
    r1: str = Field(..., max_length=100)
    r2: Any = Field(...)
    r3: bool = Field(...)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteJhgfQueryParams(BaseModel):
    """Query parameter validation for delete_jhgf"""
    q1: Optional[str] = Field(None)
    q2: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class PatchBnmmQueryParams(BaseModel):
    """Query parameter validation for patch_bnmm"""
    q1: Optional[str] = Field(None)
    q2: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class PostCvbnnnQueryParams(BaseModel):
    """Query parameter validation for post_cvbnnn"""
    q1: Optional[str] = Field(None)
    q2: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetZxcvQueryParams(BaseModel):
    """Query parameter validation for get_zxcv"""
    q1: Optional[str] = Field(None)
    q2: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class PutKjhgfdxzQueryParams(BaseModel):
    """Query parameter validation for put_kjhgfdxz"""
    q1: Optional[str] = Field(None)
    q2: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
