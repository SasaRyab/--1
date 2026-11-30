# Отчет по рефакторингу кода (SOLID)

В рамках лабораторной работы был проведен анализ кода и выполнены два рефакторинга по принципам SOLID, а также применен паттерн проектирования «Стратегия».

## 1. Нарушение принципа SRP (Single Responsibility Principle)

**«До» (нарушение):**
Изначально логика записи на прием, проверка данных и отправка уведомлений находились в одном методе `book_and_notify`.

```python

def book_and_notify(student, slot):
    # 1. Проверка прикрепления
    if not student.is_attached:
        raise ValueError("Не прикреплен")
    # 2. Проверка слота
    if not slot.is_available:
        raise ValueError("Занят")
    # 3. Создание записи
    appointment = Appointment(...)
    # 4. Отправка уведомления
    send_email(student.phone, "Вы записаны")
    return appointment
```

В чем проблема: Метод имеет три причины для изменения (правила проверки, правила создания записи, способ отправки уведомления). Это нарушает принцип единственной ответственности. Кроме того, такой код сложно тестировать.

«После» (исправление):
Код был разделен на изолированные классы и методы. Логика записи инкапсулирована в классе BookingService.

```python
class BookingService:
    def book(self, student, slot_id):
        self._validate(student, slot_id)
        appointment = self._create_appointment(student, slot_id)
        self._notifier.notify(student.phone, "Вы записаны")
        return appointment

    def _validate(self, student, slot_id):
        # Только проверки
        pass

    def _create_appointment(self, student, slot_id):
        # Только создание записи
        pass
```

Эффект: Теперь за проверку, создание и уведомление отвечают разные методы. Код стал читаемым, а тесты не требуют отправки реальных писем.
