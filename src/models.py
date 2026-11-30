"""Модели предметной области."""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class AppointmentStatus(str, Enum):
    """Статус записи."""
    ACTIVE = "active"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


@dataclass
class Student:
    """Студент."""
    id: int
    full_name: str
    phone: str
    is_attached: bool = True


@dataclass
class Doctor:
    """Врач."""
    id: int
    name: str
    speciality: str


@dataclass
class Slot:
    """Слот времени у врача."""
    id: int
    doctor_id: int
    start_time: datetime
    is_available: bool = True


@dataclass
class Appointment:
    """Запись на прием."""
    id: int
    student_id: int
    slot_id: int
    status: AppointmentStatus = AppointmentStatus.ACTIVE
    created_at: datetime = None
