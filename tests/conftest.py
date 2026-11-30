"""Фикстуры для подготовки тестовых данных."""
import pytest
from datetime import datetime
from src.models import Student, Slot
from src.services import BookingService


@pytest.fixture
def sample_student():
    """Студент, который прикреплен к поликлинике."""
    return Student(id=1, full_name="Иванов И.И.", phone="+79991234567", is_attached=True)


@pytest.fixture
def unattached_student():
    """Студент, который НЕ прикреплен."""
    return Student(id=2, full_name="Петров П.П.", phone="+79997654321", is_attached=False)


@pytest.fixture
def sample_slot():
    """Свободный слот."""
    return Slot(id=101, doctor_id=1, start_time=datetime(2026, 12, 1, 10, 0), is_available=True)


@pytest.fixture
def booking_service(sample_slot):
    """Сервис записи с одним свободным слотом."""
    return BookingService(slots={101: sample_slot})
