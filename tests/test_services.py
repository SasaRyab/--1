"""Модульные тесты для BookingService."""
import pytest


def test_book_success(booking_service, sample_student):
    """Успешная запись на свободный слот."""
    appointment = booking_service.book(sample_student, slot_id=101)

    assert appointment is not None
    assert appointment.student_id == sample_student.id
    assert appointment.status == "active"


def test_book_slot_becomes_unavailable(booking_service, sample_student):
    """После записи слот становится недоступным."""
    booking_service.book(sample_student, slot_id=101)

    slot = booking_service.get_slot(101)  # Замена _slots на публичный метод
    assert slot.is_available is False


def test_book_slot_already_taken(booking_service, sample_student):
    """Ошибка при попытке записаться на занятый слот."""
    booking_service.book(sample_student, slot_id=101)

    with pytest.raises(ValueError, match="Слот уже занят"):
        booking_service.book(sample_student, slot_id=101)


@pytest.mark.parametrize("slot_id, expected_message", [
    (999, "Слот не найден"),
    (None, "Слот не найден"),   # Пустой номер слота (из test-design.md)
    ("", "Слот не найден"),     # Пустая строка как номер слота
])
def test_book_invalid_slot(booking_service, sample_student, slot_id, expected_message):
    """Параметризованный тест: проверка записи на несуществующий/пустой слот."""
    with pytest.raises(ValueError, match=expected_message):
        booking_service.book(sample_student, slot_id)


def test_book_unattached_student(booking_service, unattached_student):
    """Ошибка, если студент не прикреплен."""
    with pytest.raises(ValueError, match="Студент не прикреплен"):
        booking_service.book(unattached_student, slot_id=101)


def test_cancel_success(booking_service, sample_student):
    """Успешная отмена записи."""
    appointment = booking_service.book(sample_student, slot_id=101)
    result = booking_service.cancel(appointment.id)

    assert result is True
    assert appointment.status == "cancelled"
    assert booking_service.get_slot(101).is_available is True  # Замена _slots


def test_cancel_not_found(booking_service):
    """Ошибка при отмене несуществующей записи."""
    with pytest.raises(ValueError, match="Запись не найдена"):
        booking_service.cancel(999)


def test_cancel_already_cancelled(booking_service, sample_student):
    """Ошибка при попытке отменить уже отмененную запись."""
    appointment = booking_service.book(sample_student, slot_id=101)
    booking_service.cancel(appointment.id)

    with pytest.raises(ValueError, match="Запись уже отменена"):
        booking_service.cancel(appointment.id)
