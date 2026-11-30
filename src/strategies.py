"""Паттерн «Стратегия» для отправки уведомлений.

Обоснование: уведомления могут отправляться разными способами
(Email, SMS, Push). Стратегия позволяет легко добавлять новые
каналы без изменения основного кода.
"""
from abc import ABC, abstractmethod


class NotificationStrategy(ABC):
    """Базовый класс стратегии уведомлений."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> bool:
        """Отправить уведомление."""
        pass


class EmailNotification(NotificationStrategy):
    """Отправка через Email."""

    def send(self, recipient: str, message: str) -> bool:
        print(f"[EMAIL] Кому: {recipient} | Сообщение: {message}")
        return True


class SmsNotification(NotificationStrategy):
    """Отправка через SMS."""

    def send(self, recipient: str, message: str) -> bool:
        print(f"[SMS] Кому: {recipient} | Сообщение: {message}")
        return True


class NotificationService:
    """Сервис уведомлений, использующий стратегию."""

    def __init__(self, strategy: NotificationStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: NotificationStrategy) -> None:
        """Сменить стратегию."""
        self._strategy = strategy

    def notify(self, recipient: str, message: str) -> bool:
        """Отправить уведомление через выбранную стратегию."""
        return self._strategy.send(recipient, message)
        
