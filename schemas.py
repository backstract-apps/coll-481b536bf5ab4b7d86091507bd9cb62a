from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class LoanApplications(BaseModel):
    loan_id: int
    user_id: int
    loan_amount: float
    loan_purpose: str
    annual_income: float
    employment_status: str
    loan_term_months: int
    application_date: str
    status: str


class ReadLoanApplications(BaseModel):
    loan_id: int
    user_id: int
    loan_amount: float
    loan_purpose: str
    annual_income: float
    employment_status: str
    loan_term_months: int
    application_date: str
    status: str
    class Config:
        from_attributes = True


class Users(BaseModel):
    user_id: int
    full_name: str
    email: str
    password: str
    phone: str
    created_at: datetime.time


class ReadUsers(BaseModel):
    user_id: int
    full_name: str
    email: str
    password: str
    phone: str
    created_at: datetime.time
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostLoanApplications(BaseModel):
    loan_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_amount: Optional[Any]=None
    loan_purpose: Optional[str]=None
    annual_income: Optional[Any]=None
    employment_status: Optional[str]=None
    loan_term_months: Optional[int]=None
    application_date: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutLoanApplicationsLoanId(BaseModel):
    loan_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_amount: Optional[Any]=None
    loan_purpose: Optional[str]=None
    annual_income: Optional[Any]=None
    employment_status: Optional[str]=None
    loan_term_months: Optional[int]=None
    application_date: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True

