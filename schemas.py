from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class BreakIntervals(BaseModel):
    work_session_id: int
    break_start_at_dt: Any
    break_end_at_dt: Optional[Any]=None
    duration_minutes: int
    is_paid: int
    is_active: int


class ReadBreakIntervals(BaseModel):
    work_session_id: int
    break_start_at_dt: Any
    break_end_at_dt: Optional[Any]=None
    duration_minutes: int
    is_paid: int
    is_active: int
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    name: str
    job_title: Optional[str]=None
    standard_hours_per_day: float
    weekly_hour_cap: float
    pay_period_start_day: str
    overtime_multiplier: float
    break_deduction_minutes: int
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    name: str
    job_title: Optional[str]=None
    standard_hours_per_day: float
    weekly_hour_cap: float
    pay_period_start_day: str
    overtime_multiplier: float
    break_deduction_minutes: int
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SessionOvertimeFlags(BaseModel):
    work_session_id: int
    flag_type: str
    threshold_minutes: int
    flagged_at_dt: Any


class ReadSessionOvertimeFlags(BaseModel):
    work_session_id: int
    flag_type: str
    threshold_minutes: int
    flagged_at_dt: Any
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WeeklyReports(BaseModel):
    user_id: int
    week_start_date: str
    week_end_date: str
    total_regular_minutes: int
    total_overtime_minutes: int
    total_break_minutes: int
    total_net_worked_minutes: int
    pdf_export_url: Optional[str]=None
    pdf_exported_at_dt: Optional[Any]=None
    generated_at_dt: Any


class ReadWeeklyReports(BaseModel):
    user_id: int
    week_start_date: str
    week_end_date: str
    total_regular_minutes: int
    total_overtime_minutes: int
    total_break_minutes: int
    total_net_worked_minutes: int
    pdf_export_url: Optional[str]=None
    pdf_exported_at_dt: Optional[Any]=None
    generated_at_dt: Any
    class Config:
        from_attributes = True


class WorkSessions(BaseModel):
    user_id: int
    clock_in_at_dt: Any
    clock_out_at_dt: Optional[Any]=None
    session_date: str
    total_break_minutes: int
    net_worked_minutes: int
    regular_minutes: int
    overtime_minutes: int
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadWorkSessions(BaseModel):
    user_id: int
    clock_in_at_dt: Any
    clock_out_at_dt: Optional[Any]=None
    session_date: str
    total_break_minutes: int
    net_worked_minutes: int
    regular_minutes: int
    overtime_minutes: int
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostSessionOvertimeFlags(BaseModel):
    work_session_id: Union[int, float] = Field(...)
    flag_type: str = Field(..., max_length=20)
    threshold_minutes: Union[int, float] = Field(...)
    flagged_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutSessionOvertimeFlagsId(BaseModel):
    id: str = Field(..., max_length=100)
    work_session_id: Union[int, float] = Field(...)
    flag_type: str = Field(..., max_length=20)
    threshold_minutes: Union[int, float] = Field(...)
    flagged_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    job_title: Optional[str]=None
    standard_hours_per_day: Any = Field(...)
    weekly_hour_cap: Any = Field(...)
    pay_period_start_day: str = Field(..., max_length=10)
    overtime_multiplier: Any = Field(...)
    break_deduction_minutes: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    job_title: Optional[str]=None
    standard_hours_per_day: Any = Field(...)
    weekly_hour_cap: Any = Field(...)
    pay_period_start_day: str = Field(..., max_length=10)
    overtime_multiplier: Any = Field(...)
    break_deduction_minutes: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWeeklyReports(BaseModel):
    user_id: Union[int, float] = Field(...)
    week_start_date: str = Field(..., max_length=100)
    week_end_date: str = Field(..., max_length=100)
    total_regular_minutes: Union[int, float] = Field(...)
    total_overtime_minutes: Union[int, float] = Field(...)
    total_break_minutes: Union[int, float] = Field(...)
    total_net_worked_minutes: Union[int, float] = Field(...)
    pdf_export_url: Optional[str]=None
    pdf_exported_at_dt: Optional[str]=None
    generated_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutWeeklyReportsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    week_start_date: str = Field(..., max_length=100)
    week_end_date: str = Field(..., max_length=100)
    total_regular_minutes: Union[int, float] = Field(...)
    total_overtime_minutes: Union[int, float] = Field(...)
    total_break_minutes: Union[int, float] = Field(...)
    total_net_worked_minutes: Union[int, float] = Field(...)
    pdf_export_url: Optional[str]=None
    pdf_exported_at_dt: Optional[str]=None
    generated_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostBreakIntervals(BaseModel):
    work_session_id: Union[int, float] = Field(...)
    break_start_at_dt: str = Field(..., max_length=100)
    break_end_at_dt: Optional[str]=None
    duration_minutes: Union[int, float] = Field(...)
    is_paid: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutBreakIntervalsId(BaseModel):
    id: str = Field(..., max_length=100)
    work_session_id: Union[int, float] = Field(...)
    break_start_at_dt: str = Field(..., max_length=100)
    break_end_at_dt: Optional[str]=None
    duration_minutes: Union[int, float] = Field(...)
    is_paid: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostWorkSessions(BaseModel):
    user_id: Union[int, float] = Field(...)
    clock_in_at_dt: str = Field(..., max_length=100)
    clock_out_at_dt: Optional[str]=None
    session_date: str = Field(..., max_length=100)
    total_break_minutes: Union[int, float] = Field(...)
    net_worked_minutes: Union[int, float] = Field(...)
    regular_minutes: Union[int, float] = Field(...)
    overtime_minutes: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWorkSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    clock_in_at_dt: str = Field(..., max_length=100)
    clock_out_at_dt: Optional[str]=None
    session_date: str = Field(..., max_length=100)
    total_break_minutes: Union[int, float] = Field(...)
    net_worked_minutes: Union[int, float] = Field(...)
    regular_minutes: Union[int, float] = Field(...)
    overtime_minutes: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSessionOvertimeFlagsIdQueryParams(BaseModel):
    """Query parameter validation for get_session_overtime_flags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWorkSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_work_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSessionOvertimeFlagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_session_overtime_flags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWeeklyReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_weekly_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWeeklyReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_weekly_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBreakIntervalsIdQueryParams(BaseModel):
    """Query parameter validation for get_break_intervals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBreakIntervalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_break_intervals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWorkSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_work_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
