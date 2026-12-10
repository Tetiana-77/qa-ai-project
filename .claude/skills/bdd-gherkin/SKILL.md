
---
name: bdd-gherkin
description: Перетворює функціональні вимоги на BDD-сценарії мовою Gherkin для автоматизованого тестування з Behave. Використовуй, коли потрібно створити Feature-файл або Given When Then сценарії.
---

# BDD Gherkin Skill

## 1. Призначення

Skill призначений для перетворення вимог до програмного забезпечення на BDD-сценарії у форматі Gherkin.

## 2. Умови активації

Активуй Skill, якщо користувач:
- просить створити Gherkin-сценарії;
- надає user story;
- надає acceptance criteria;
- просить підготувати BDD-тестування;
- хоче перетворити тест-кейси на Feature-файл.

## 3. Вхідні дані

- Функціональні вимоги.
- Бізнес-правила.
- User story.
- Acceptance criteria.

## 4. Правила Gherkin

Використовуй ключові слова:

- Feature
- Background
- Scenario
- Scenario Outline
- Examples
- Given
- When
- Then
- And
- But

## 5. Послідовність роботи

1. Проаналізуй вимоги.
2. Визнач основну функціональність.
3. Сформуй Feature.
4. Визнач передумови через Given.
5. Опиши дію через When.
6. Опиши очікуваний результат через Then.
7. Додай негативні сценарії.
8. За потреби використай Scenario Outline та Examples.

## 6. Формат результату

Створи Feature-файл:

```gherkin
Feature: Item management

  Scenario: Successfully retrieve an existing item
    Given an item with ID 1 exists
    When the client requests item with ID 1
    Then the response status should be 200
    And the item details should be returned
```

## 7. Контроль якості

- Один сценарій повинен перевіряти одну бізнес-поведінку.
- Сценарії повинні бути зрозумілими бізнес-користувачам.
- Не використовуй технічні деталі реалізації без необхідності.
- Перевіряй синтаксис Gherkin.
- Не вигадуй бізнес-правила.
