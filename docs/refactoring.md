# Рефакторинг: SOLID и паттерн «Стратегия»

## 1. Нарушение SRP (Single Responsibility Principle)

**«До» (нарушение):**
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
