"""
Модуль для работы с буфером обмена Windows
"""

import tkinter as tk
import logging
from typing import Optional

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ClipboardManager:
    """Класс для управления буфером обмена"""
    
    def __init__(self):
        """Инициализация менеджера буфера обмена"""
        self._root: Optional[tk.Tk] = None
    
    def copy_to_clipboard(self, text: str) -> bool:
        """
        Копирует текст в буфер обмена.
        
        Args:
            text: Текст для копирования
            
        Returns:
            True если копирование успешно, False в противном случае
            
        Example:
            >>> manager = ClipboardManager()
            >>> manager.copy_to_clipboard("Hello World")
            True
        """
        if not text:
            logger.warning("Попытка скопировать пустую строку")
            return False
        
        try:
            # Создаём временное окно tkinter для доступа к буферу
            self._root = tk.Tk()
            self._root.withdraw()  # Скрываем окно
            
            # Очищаем буфер и добавляем новый текст
            self._root.clipboard_clear()
            self._root.clipboard_append(text)
            self._root.update()  # Обновляем буфер
            
            logger.info(f"Текст скопирован в буфер: {text[:3]}***")
            return True
            
        except Exception as e:
            logger.error(f"Ошибка при копировании в буфер: {e}")
            return False
            
        finally:
            # Закрываем временное окно
            if self._root:
                self._root.destroy()
                self._root = None
    
    def get_clipboard_text(self) -> Optional[str]:
        """
        Получает текст из буфера обмена.
        
        Returns:
            Текст из буфера обмена или None при ошибке
            
        Example:
            >>> manager = ClipboardManager()
            >>> text = manager.get_clipboard_text()
            >>> print(text)
            'Hello World'
        """
        try:
            self._root = tk.Tk()
            self._root.withdraw()
            
            text = self._root.clipboard_get()
            logger.info(f"Текст получен из буфера: {text[:3]}***")
            return text
            
        except tk.TclError:
            logger.warning("Буфер обмена пуст или содержит не текст")
            return None
            
        except Exception as e:
            logger.error(f"Ошибка при чтении из буфера: {e}")
            return None
            
        finally:
            if self._root:
                self._root.destroy()
                self._root = None
    
    def clear_clipboard(self) -> bool:
        """
        Очищает буфер обмена.
        
        Returns:
            True если очистка успешна, False в противном случае
            
        Example:
            >>> manager = ClipboardManager()
            >>> manager.clear_clipboard()
            True
        """
        try:
            self._root = tk.Tk()
            self._root.withdraw()
            
            self._root.clipboard_clear()
            self._root.update()
            
            logger.info("Буфер обмена очищен")
            return True
            
        except Exception as e:
            logger.error(f"Ошибка при очистке буфера: {e}")
            return False
            
        finally:
            if self._root:
                self._root.destroy()
                self._root = None


# Глобальный экземпляр для удобства использования
_clipboard_manager = ClipboardManager()


def copy_to_clipboard(text: str) -> bool:
    """
    Копирует текст в буфер обмена (глобальная функция).
    
    Args:
        text: Текст для копирования
        
    Returns:
        True если копирование успешно, False в противном случае
    """
    return _clipboard_manager.copy_to_clipboard(text)


def get_clipboard_text() -> Optional[str]:
    """
    Получает текст из буфера обмена (глобальная функция).
    
    Returns:
        Текст из буфера обмена или None при ошибке
    """
    return _clipboard_manager.get_clipboard_text()


def clear_clipboard() -> bool:
    """
    Очищает буфер обмена (глобальная функция).
    
    Returns:
        True если очистка успешна, False в противном случае
    """
    return _clipboard_manager.clear_clipboard()


if __name__ == "__main__":
    # Тестирование модуля
    print("=== Тестирование менеджера буфера обмена ===\n")
    
    manager = ClipboardManager()
    
    # Тест копирования
    test_text = "TestPassword123!@#"
    print(f"Копирование текста: {test_text}")
    result = manager.copy_to_clipboard(test_text)
    print(f"Результат: {'Успешно' if result else 'Ошибка'}\n")
    
    # Тест чтения
    print("Чтение из буфера:")
    retrieved = manager.get_clipboard_text()
    print(f"Получено: {retrieved}\n")
    
    # Тест очистки
    print("Очистка буфера:")
    result = manager.clear_clipboard()
    print(f"Результат: {'Успешно' if result else 'Ошибка'}\n")
    
    # Проверка после очистки
    print("Проверка после очистки:")
    retrieved = manager.get_clipboard_text()
    print(f"Получено: {retrieved}")
