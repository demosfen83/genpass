"""
Instant Password Generator - Точка входа приложения

Легковесная утилита для генерации криптографически безопасных паролей.
"""

import sys
import logging
import tkinter as tk
from tkinter import messagebox

# Добавляем текущую директорию в путь для импорта модулей
sys.path.insert(0, '.')

from gui_window import create_window

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('password_generator.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def main():
    """
    Главная функция приложения.
    
    Создаёт GUI окно и запускает главный цикл обработки событий.
    """
    try:
        logger.info("=" * 50)
        logger.info("Запуск Instant Password Generator")
        logger.info("=" * 50)
        
        # Создаём и запускаем GUI окно
        root = create_window()
        
        # Запускаем главный цикл
        root.mainloop()
        
        logger.info("Приложение завершено корректно")
        
    except KeyboardInterrupt:
        logger.info("Приложение остановлено пользователем")
        sys.exit(0)
        
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}", exc_info=True)
        
        # Показываем ошибку пользователю
        try:
            error_root = tk.Tk()
            error_root.withdraw()
            messagebox.showerror(
                "Critical Error",
                f"An unexpected error occurred:\n\n{str(e)}\n\n"
                f"Check 'password_generator.log' for details."
            )
            error_root.destroy()
        except:
            pass
        
        sys.exit(1)


if __name__ == "__main__":
    main()
