from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class BreakIntervals(Base):
    __tablename__ = "break_intervals"

    id = Column(Integer, primary_key=True, autoincrement=True)
    work_session_id = Column(Integer)
    break_start_at_dt = Column(DateTime, server_default=text_sql("now()"))
    break_end_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    duration_minutes = Column(Integer)
    is_paid = Column(Integer)
    is_active = Column(Integer)


class Profiles(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    name = Column(String)
    job_title = Column(String, nullable=True)
    standard_hours_per_day = Column(Float)
    weekly_hour_cap = Column(Float)
    pay_period_start_day = Column(String)
    overtime_multiplier = Column(Float)
    break_deduction_minutes = Column(Integer)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SessionOvertimeFlags(Base):
    __tablename__ = "session_overtime_flags"

    id = Column(Integer, primary_key=True, autoincrement=True)
    work_session_id = Column(Integer)
    flag_type = Column(String)
    threshold_minutes = Column(Integer)
    flagged_at_dt = Column(DateTime, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class WeeklyReports(Base):
    __tablename__ = "weekly_reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    week_start_date = Column(String)
    week_end_date = Column(String)
    total_regular_minutes = Column(Integer)
    total_overtime_minutes = Column(Integer)
    total_break_minutes = Column(Integer)
    total_net_worked_minutes = Column(Integer)
    pdf_export_url = Column(String, nullable=True)
    pdf_exported_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    generated_at_dt = Column(DateTime, server_default=text_sql("now()"))


class WorkSessions(Base):
    __tablename__ = "work_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    clock_in_at_dt = Column(DateTime, server_default=text_sql("now()"))
    clock_out_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    session_date = Column(String)
    total_break_minutes = Column(Integer)
    net_worked_minutes = Column(Integer)
    regular_minutes = Column(Integer)
    overtime_minutes = Column(Integer)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


