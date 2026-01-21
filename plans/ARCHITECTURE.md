# Instant Password Generator - Техническое Задание

## Обзор проекта

**Название:** Instant Password Generator
**Версия:** 2.0.0 (GUI Edition)
**Тип приложения:** Легковесная утилита для Windows
**Режим работы:** GUI приложение с окном

---

## 1. Выбор стека технологий

### Рекомендуемый стек: Python + tkinter

**Обоснование выбора Python + tkinter:**

| Критерий | Python + tkinter | C#/.NET (WinForms) |
|----------|------------------|---------------------|
| **Скорость разработки** | ✅ Высокая (минимальный код) | ⚠️ Средняя (больше шаблонного кода) |
| **GUI библиотека** | ✅ tkinter (встроенный, нет зависимостей) | ✅ WinForms (требует .NET) |
| **Криптография** | ✅ secrets (встроенный модуль) | ✅ RandomNumberGenerator |
| **Упаковка в .exe** | ✅ PyInstaller (простой) | ✅ .NET CLI (стандартный) |
| **Размер .exe** | ✅ ~8-12 MB (без pynput) | ✅ ~5-10 MB |
| **Запуск без зависимостей** | ✅ Самодостаточный .exe | ✅ Нативный для Windows |
| **Кроссплатформенность** | ✅ Возможна | ❌ Windows только |

### Итог: Python + tkinter выбран за встроенный GUI (без дополнительных зависимостей) и скорость разработки.

---

## 2. Архитектура приложения

### 2.1. Диаграмма компонентов

```mermaid
graph TB
    subgraph "Instant Password Generator"
        A[main.py<br/>Точка входа]
        B[password_generator.py<br/>Генератор паролей]
        C[clipboard_manager.py<br/>Менеджер буфера]
        D[gui_window.py<br/>GUI окно]
    end
    
    subgraph "Windows System"
        E[Clipboard API]
        F[Window Manager]
    end
    
    A --> B
    A --> C
    A --> D
    
    D <--> F
    C <--> E
    
    D -->|Generate button| B
    B -->|password| D
    D -->|Copy button| C
```

### 2.2. Описание модулей

#### Модуль 1: `password_generator.py`
**Ответственность:** Генерация криптографически безопасных паролей

**Функции:**
- `generate_password(length=10)` - генерирует пароль заданной длины
- Использует модуль `secrets` для криптографической безопасности
- Набор символов: `a-z`, `A-Z`, `0-9`, `#$%&+<=>?@`

**Алгоритм:**
```python
import secrets
import string

CHARSET = string.ascii_letters + string.digits + '#$%&+<=>?@'

def generate_password(length=10):
    return ''.join(secrets.choice(CHARSET) for _ in range(length))
```

#### Модуль 2: `clipboard_manager.py`
**Ответственность:** Запись текста в буфер обмена Windows

**Функции:**
- `copy_to_clipboard(text)` - копирует текст в буфер обмена
- Использует встроенный `tkinter` (без дополнительных зависимостей)

**Алгоритм:**
```python
import tkinter as tk

def copy_to_clipboard(text):
    root = tk.Tk()
    root.withdraw()  # Скрываем окно
    root.clipboard_clear()
    root.clipboard_append(text)
    root.update()  # Обновляем буфер
    root.destroy()
```

#### Модуль 3: `gui_window.py`
**Ответственность:** Создание и управление GUI окном

**Функции:**
- `create_window()` - создаёт главное окно приложения
- `generate_password()` - генерирует пароль и отображает его
- `copy_password()` - копирует текущий пароль в буфер
- Обработка событий кнопок

**Интерфейс:**
```
┌─────────────────────────────────┐
│     Password Generator          │
├─────────────────────────────────┤
│                                 │
│  ┌─────────────────────────┐    │
│  │  Generated Password:    │    │
│  │  [aB3#xK9$&mP]          │    │
│  └─────────────────────────┘    │
│                                 │
│  ┌──────────┐  ┌──────────┐    │
│  │Generate  │  │  Copy    │    │
│  └──────────┘  └──────────┘    │
│                                 │
│  [x] Copy to clipboard automatically │
└─────────────────────────────────┘
```

#### Модуль 4: `main.py`
**Ответственность:** Точка входа и инициализация приложения

**Функции:**
- Инициализация всех компонентов
- Запуск GUI окна
- Обработка событий
- Graceful shutdown

---

## 3. Поток выполнения (Workflow)

```mermaid
sequenceDiagram
    participant User as Пользователь
    participant GUI as GUI Window
    participant Generator as Password Generator
    participant Clipboard as Clipboard Manager
    
    User->>GUI: Нажимает "Generate"
    GUI->>Generator: Запрос пароля
    Generator-->>GUI: Пароль: "aB3#xK9$&mP"
    GUI-->>User: Отображает пароль
    
    alt Автокопирование включено
        GUI->>Clipboard: Копировать автоматически
        Clipboard-->>User: Пароль в буфере
    end
    
    User->>GUI: Нажимает "Copy"
    GUI->>Clipboard: Копировать пароль
    Clipboard-->>User: Пароль в буфере
```

---

## 4. Технические требования

### 4.1. Спецификация пароля
- **Длина:** Строго 10 символов
- **Набор символов:** 
  - Нижний регистр: `a-z` (26 символов)
  - Верхний регистр: `A-Z` (26 символов)
  - Цифры: `0-9` (10 символов)
  - Спецсимволы: `#$%&+<=>?@` (10 символов)
- **Всего символов:** 72
- **Энтропия:** log₂(72¹⁰) ≈ 61.4 бит (криптографически безопасно)

### 4.2. Интерфейс пользователя
- **Тип:** GUI окно (tkinter)
- **Размер:** 400x250 пикселей
- **Стиль:** Минималистичный, современный
- **Позиционирование:** По центру экрана

### 4.3. Режим работы
- **Тип:** GUI приложение с окном
- **Автокопирование:** Опционально (checkbox)
- **Закрытие:** Кнопка "X" закрывает приложение

---

## 5. Зависимости (requirements.txt)

```
# Встроенные модули Python (не требуют установки)
# - tkinter (GUI)
# - secrets (криптография)
# - string (наборы символов)

# Внешние зависимости (минимальный набор)
# Нет! Все функции реализованы на встроенных модулях
```

---

## 6. Потенциальные проблемы и решения

### 6.1. Конфликты с антивирусами

| Проблема | Решение |
|----------|---------|
| Ложные срабатывания при сканировании | ✅ Без хуков клавиатуры - минимальный риск. Добавить цифровую подпись при необходимости |

### 6.2. Права доступа к буферу обмена

| Проблема | Решение |
|----------|---------|
| Windows может блокировать доступ к буферу | ✅ Запуск с правами текущего пользователя (достаточно для clipboard) |
| Конфликты с другими приложениями | ✅ Использовать встроенный tkinter clipboard API |

### 6.3. Производительность GUI

| Проблема | Решение |
|----------|---------|
| tkinter может быть медленным на старых системах | ✅ Минималистичный интерфейс, без сложных анимаций |
| Утечки памяти при долгой работе | ✅ Правильный cleanup при закрытии окна |

### 6.4. Упаковка в .exe

| Проблема | Решение |
|----------|---------|
| Большой размер .exe (~8-12 MB) | ✅ Использовать `--onefile` + UPX сжатие |
| Ложные срабатывания антивирусов | ✅ Добавить цифровую подпись, исключить UPX если нужно |
| Медленный запуск при первом использовании | ✅ Предупредить пользователя в README |

---

## 7. Структура проекта

```
genpass/
├── src/
│   ├── __init__.py
│   ├── main.py                 # Точка входа
│   ├── password_generator.py   # Генератор паролей
│   ├── clipboard_manager.py    # Менеджер буфера
│   └── gui_window.py           # GUI окно
├── assets/
│   └── icon.ico                # Иконка приложения (опционально)
├── build.py                    # Скрипт упаковки
├── requirements.txt            # Зависимости (пустой)
├── README.md                   # Документация
└── .gitignore                  # Git ignore
```

---

## 8. План реализации (Roadmap)

### Этап 1: Базовая функциональность
- [ ] Создать структуру проекта
- [ ] Реализовать `password_generator.py`
- [ ] Реализовать `clipboard_manager.py`
- [ ] Создать простой тестовый скрипт

### Этап 2: GUI окно
- [ ] Реализовать `gui_window.py` с tkinter
- [ ] Создать интерфейс с кнопками
- [ ] Добавить поле вывода пароля
- [ ] Интегрировать генератор и clipboard

### Этап 3: Интеграция
- [ ] Создать `main.py` с оркестрацией
- [ ] Добавить graceful shutdown
- [ ] Обработка ошибок
- [ ] Добавить checkbox для автокопирования

### Этап 4: Упаковка
- [ ] Создать `build.py` с PyInstaller
- [ ] Настроить параметры сборки
- [ ] Тестирование .exe на чистой системе

### Этап 5: Документация
- [ ] Написать README.md
- [ ] Создать инструкции по установке
- [ ] Добавить FAQ

---

## 9. Рекомендации по коду

### 9.1. Безопасность
```python
# ✅ ПРАВИЛЬНО - криптографически безопасно
import secrets
password = ''.join(secrets.choice(CHARSET) for _ in range(10))

# ❌ НЕПРАВИЛЬНО - предсказуемо
import random
password = ''.join(random.choice(CHARSET) for _ in range(10))
```

### 9.2. Обработка ошибок
```python
import logging

def generate_and_copy():
    try:
        password = generate_password()
        copy_to_clipboard(password)
        logging.info(f"Password generated and copied: {password[:3]}***")
    except Exception as e:
        logging.error(f"Failed to generate password: {e}")
```

### 9.3. Graceful Shutdown
```python
import tkinter as tk

def on_closing():
    logging.info("Shutting down gracefully...")
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)
```

### 9.4. Автокопирование (опционально)
```python
def generate_password_with_auto_copy():
    password = generate_password()
    display_password(password)
    if auto_copy_var.get():
        copy_to_clipboard(password)
```

---

## 10. Упаковка в .exe

### 10.1. PyInstaller конфигурация

**Команда:**
```bash
pyinstaller --onefile --windowed --icon=assets/icon.ico --name="InstantPasswordGen" src/main.py
```

**Параметры:**
- `--onefile`: Один .exe файл
- `--windowed`: Без консольного окна (скрытый режим)
- `--icon`: Иконка приложения
- `--name`: Имя выходного файла

### 10.2. Оптимизация размера

**С UPX сжатием:**
```bash
pyinstaller --onefile --windowed --icon=assets/icon.ico --name="InstantPasswordGen" --upx-dir=./upx src/main.py
```

**Без UPX (если антивирус блокирует):**
```bash
pyinstaller --onefile --windowed --icon=assets/icon.ico --name="InstantPasswordGen" --noupx src/main.py
```

### 10.3. Цифровая подпись (опционально)

```bash
signtool sign /f certificate.pfx /p password /t http://timestamp.digicert.com dist/InstantPasswordGen.exe
```

---

## 11. Метрики качества

| Метрика | Цель |
|---------|------|
| Время генерации пароля | < 10 мс |
| Время копирования в буфер | < 50 мс |
| Общее время реакции на кнопку | < 100 мс |
| Размер .exe файла | < 12 MB |
| Потребление памяти | < 30 MB |
| CPU при простое | < 1% |

---

## 12. Дополнительные функции (для будущих версий)

- [ ] Настройка длины пароля
- [ ] Выбор набора символов
- [ ] История сгенерированных паролей
- [ ] Звуковое уведомление при генерации
- [ ] Автозапуск при старте Windows
- [ ] Тёмная тема интерфейса
- [ ] Горячая клавиша для быстрой генерации (опционально)

---

## 13. Заключение

Данная архитектура обеспечивает:
- ✅ Криптографическую безопасность паролей
- ✅ Мгновенную генерацию и копирование
- ✅ Минимальное потребление ресурсов
- ✅ Простоту разработки и поддержки
- ✅ Возможность упаковки в один .exe файл
- ✅ Отсутствие внешних зависимостей (только встроенные модули Python)

Рекомендуемый стек (Python + tkinter) выбран за:
- Встроенный GUI без дополнительных зависимостей
- Минимальный размер .exe (~8-12 MB вместо 15-20 MB)
- Отсутствие конфликтов с антивирусами (нет keyboard hooks)
- Простоту разработки и поддержки
