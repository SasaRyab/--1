"""Сервисы для работы с записями."""
from datetime import datetime
from src.models import Appointment, Slot, Student, AppointmentStatus
from src.strategies import NotificationService, EmailNotification


class BookingService:
    """Сервис записи на прием."""

    def __init__(self, slots: dict[int, Slot]):
        self._slots = slots
        self._appointments: dict[int, Appointment] = {}
        self._next_id = 1
        self._notifier = NotificationService(EmailNotification())

    def get_slot(self, slot_id: int) -> Slot | None:
        """Публичный метод для получения слота по ID (используется в тестах)."""
        return self._slots.get(slot_id)

    def _validate(self, student: Student, slot_id: int) -> Slot:
        """Проверяет возможность записи и возвращает слот."""
        if not student.is_attached:
            raise ValueError("Студент не прикреплен к поликлинике")
        
        slot = self._slots.get(slot_id)
        if slot is None:
            raise ValueError("Слот не найден")
        if not slot.is_available:
            raise ValueError("Слот уже занят")
        
        return slot

    def _create_appointment(self, student: Student, slot: Slot) -> Appointment:
        """Создает запись и бронирует слот."""
        slot.is_available = False
        appointment = Appointment(
            id=self._next_id,
            student_id=student.id,
            slot_id=slot.id,
            created_at=datetime.now(),
        )
        self._appointments[self._next_id] = appointment
        self._next_id += 1
        return appointment

    def book(self, student: Student, slot_id: int) -> Appointment:
        """Записать студента на слот."""
        slot = self._validate(student, slot_id)
        appointment = self._create_appointment(student, slot)
        
        self._notifier.notify(
            student.phone,
            f"Вы записаны на {slot.start_time.strftime('%d.%m.%Y %H:%M')}",
        )
        return appointment
        
    def cancel(self, appointment_id: int) -> bool:
        """Отменить запись."""
        appointment = self._appointments.get(appointment_id)
        if appointment is None:
            raise ValueError("Запись не найдена")
        if appointment.status != AppointmentStatus.ACTIVE:
            raise ValueError("Запись уже отменена или завершена")

        appointment.status = AppointmentStatus.CANCELLED
        slot = self._slots.get(appointment.slot_id)
        if slot is not None:
            slot.is_available = True
        return True

