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


async def get_cvb(request: Request, db: Session):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def delete_jhgf(request: Request, db: Session, q1: str, q2: Union[int, float]):
    header_h1: str = request.headers.get("header-h1")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"h1": "header_h1", "q1": q1, "q2": q2},
    }
    return res


async def get_asd(request: Request, db: Session):
    header_asd: str = request.headers.get("header-asd")

    header_erty: str = request.headers.get("header-erty")

    ghjjj = str(request.state.request_id_middleware)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {
            "cvb": "header_asd",
            "ert": ghjjj,
            "hjk": request.state.request_id_middleware,
            "xcv": "header_erty",
        },
    }
    return res


async def patch_bnmm(
    request: Request, db: Session, request: Request, raw_data: schemas.PatchBnmm
):
    r1: str = raw_data.r1

    header_h1: str = request.headers.get("header-h1")
    r2: Union[int, float] = raw_data.r2

    header_h1: str = request.headers.get("header-h1")
    r3: bool = raw_data.r3

    header_h1: str = request.headers.get("header-h1")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"h1": "header_h1", "q1": q1, "q2": q2, "r1": r1, "r2": r2, "r3": r3},
    }
    return res


async def post_cvbnnn(
    request: Request, db: Session, request: Request, raw_data: schemas.PostCvbnnn
):
    sotoring: str = raw_data.sotoring

    header_h1: str = request.headers.get("header-h1")
    intoring: Union[int, float] = raw_data.intoring

    header_h1: str = request.headers.get("header-h1")
    botoring: bool = raw_data.botoring

    header_h1: str = request.headers.get("header-h1")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {
            "h1": "header_h1",
            "q1": q1,
            "q2": q2,
            "botoring": botoring,
            "intoring": intoring,
            "sotoring": sotoring,
        },
    }
    return res


async def get_zxcv(request: Request, db: Session, q1: str, q2: str):
    header_h1: str = request.headers.get("header-h1")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"h1": "header_h1", "q1": q1, "q2": q2},
    }
    return res


async def put_kjhgfdxz(
    request: Request, db: Session, request: Request, raw_data: schemas.PutKjhgfdxz
):
    r1: str = raw_data.r1

    header_h1: str = request.headers.get("header-h1")
    r2: Union[int, float] = raw_data.r2

    header_h1: str = request.headers.get("header-h1")
    r3: bool = raw_data.r3

    header_h1: str = request.headers.get("header-h1")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"h1": "header_h1", "q1": q1, "q2": q2, "r1": r1, "r2": r2, "r3": r3},
    }
    return res
