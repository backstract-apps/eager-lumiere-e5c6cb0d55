from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Coupons(BaseModel):
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadCoupons(BaseModel):
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingRecords(BaseModel):
    vehicle_id: Optional[int]=None
    slot_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None


class ReadParkingRecords(BaseModel):
    vehicle_id: Optional[int]=None
    slot_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadVehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    record_id: Optional[int]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None


class ReadPayments(BaseModel):
    record_id: Optional[int]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    payment_id: Optional[int]=None
    coupon_id: Optional[int]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None


class ReadTransactions(BaseModel):
    payment_id: Optional[int]=None
    coupon_id: Optional[int]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True




class PostVehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Optional[int]=None
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSlotsId(BaseModel):
    id: Optional[int]=None
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None

    @field_validator('email')
    def validate_email(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'email' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'email' does not match regex pattern")
        return value
    password_hash: Optional[str]=None

    @field_validator('password_hash')
    def validate_password_hash(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'password_hash' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9!@#$%^&*()-_+=]{8,64}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'password_hash' does not match regex pattern")
        return value
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingRecords(BaseModel):
    vehicle_id: Optional[int]=None
    slot_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingRecordsId(BaseModel):
    id: Optional[int]=None
    vehicle_id: Optional[int]=None
    slot_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCoupons(BaseModel):
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCouponsId(BaseModel):
    id: Optional[int]=None
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    payment_id: Optional[int]=None
    coupon_id: Optional[int]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Optional[int]=None
    payment_id: Optional[int]=None
    coupon_id: Optional[int]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    record_id: Optional[int]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Optional[int]=None
    record_id: Optional[int]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

