
---
description: Аналізує помилки pytest та Allure і створює структурований Jira Bug Report.
---

# /analyze-fail

## Призначення
Аналіз падіння автоматизованих тестів.

## Вхідні дані
- Лог pytest.
- Traceback.
- Шлях до звіту Allure.
- Назва тесту, який завершився помилкою.

## Інструкції виконання

1. Прочитай AGENTS.md.
2. Активуй Failure Triage Skill.
3. Отримай лог або результати тестування.
4. Визнач тест, який завершився помилкою.
5. Проаналізуй traceback.
6. Визнач можливу причину:
   - Product Defect;
   - Automation Defect;
   - Environment Issue.
7. Визнач Actual Result.
8. Визнач Expected Result.
9. Запропонуй спосіб виправлення.
10. Сформуй Jira Bug Report.

## Формат результату

### Summary
Короткий опис помилки.

### Steps to Reproduce
Кроки відтворення.

### Actual Result
Фактичний результат.

### Expected Result
Очікуваний результат.

### Severity
Critical / Major / Minor / Trivial.

### Priority
P1 / P2 / P3 / P4.

### Root Cause
Можлива причина.

### Suggested Fix
Рекомендація щодо виправлення.

## Обмеження
- Не вигадуй результати тестів.
- Не приховуй важливі помилки.
- Не додавай секрети до звітів.
- Якщо даних недостатньо, зазнач це.

