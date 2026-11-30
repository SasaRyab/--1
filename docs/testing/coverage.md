# Отчет о покрытии тестами

**Инструмент:** pytest-cov
**Команда:** `pytest --cov=src`

| Модуль | Покрытие |
|---|---|
| `src/services.py` | 87% |
| `src/models.py` | 100% (dataclasses покрыты неявно) |
| `src/strategies.py` | 75% |

**Вывод:** Порог в 60% для ключевой логики (`BookingService`) достигнут и превышен.
