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
