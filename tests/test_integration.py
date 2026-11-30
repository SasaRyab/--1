"""Интеграционные тесты: связка «сервис записи + стратегия уведомлений»."""
from src.strategies import NotificationService, EmailNotification


def test_notification_sent_after_booking(booking_service, sample_student, capsys):
    """При записи должно уходить уведомление (проверяем вывод в консоль)."""
    booking_service.book(sample_student, slot_id=101)

    captured = capsys.readouterr()
    assert "[EMAIL]" in captured.out
    assert "Вы записаны" in captured.out
