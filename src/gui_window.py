"""
Модуль GUI окна приложения
"""

import tkinter as tk
from tkinter import ttk, messagebox
import logging
from typing import Optional, Callable

from password_generator import generate_password, calculate_entropy, get_charset_info
from clipboard_manager import copy_to_clipboard

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PasswordGeneratorWindow:
    """Класс GUI окна генератора паролей"""
    
    def __init__(self, root: tk.Tk):
        """
        Инициализация главного окна приложения.
        
        Args:
            root: Корневое окно tkinter
        """
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        
        # Центрирование окна на экране
        self.center_window()
        
        # Текущий пароль
        self.current_password: Optional[str] = None
        
        # Переменная для автокопирования
        self.auto_copy_var = tk.BooleanVar(value=True)
        
        # Создание интерфейса
        self.create_widgets()
        
        # Обработка закрытия окна
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        logger.info("GUI окно инициализировано")
    
    def center_window(self):
        """Центрирует окно на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Создаёт все виджеты интерфейса"""
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Заголовок
        title_label = ttk.Label(
            main_frame,
            text="Password Generator",
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Информация о наборе символов
        charset_info = get_charset_info()
        info_text = (
            f"Символов: {charset_info['total']} "
            f"(a-z: {charset_info['lowercase']}, "
            f"A-Z: {charset_info['uppercase']}, "
            f"0-9: {charset_info['digits']}, "
            f"спец: {charset_info['special']})"
        )
        info_label = ttk.Label(
            main_frame,
            text=info_text,
            font=("Arial", 9),
            foreground="gray"
        )
        info_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
        # Поле для отображения пароля
        password_frame = ttk.LabelFrame(main_frame, text="Generated Password", padding="10")
        password_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        self.password_entry = ttk.Entry(
            password_frame,
            font=("Consolas", 14),
            width=30,
            justify="center"
        )
        self.password_entry.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # Кнопка показа/скрытия пароля
        self.show_password = tk.BooleanVar(value=False)
        self.show_password_btn = ttk.Checkbutton(
            password_frame,
            text="Show",
            variable=self.show_password,
            command=self.toggle_password_visibility
        )
        self.show_password_btn.grid(row=0, column=1, padx=(10, 0))
        
        # Информация об энтропии
        self.entropy_label = ttk.Label(
            main_frame,
            text=f"Энтропия: {calculate_entropy(10)} бит",
            font=("Arial", 9),
            foreground="green"
        )
        self.entropy_label.grid(row=3, column=0, columnspan=2, pady=(0, 20))
        
        # Кнопки
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=(0, 20))
        
        self.generate_btn = ttk.Button(
            button_frame,
            text="Generate",
            command=self.generate_password,
            width=15
        )
        self.generate_btn.grid(row=0, column=0, padx=(0, 10))
        
        self.copy_btn = ttk.Button(
            button_frame,
            text="Copy",
            command=self.copy_password,
            width=15,
            state="disabled"
        )
        self.copy_btn.grid(row=0, column=1, padx=(10, 0))
        
        # Checkbox для автокопирования
        self.auto_copy_checkbox = ttk.Checkbutton(
            main_frame,
            text="Copy to clipboard automatically",
            variable=self.auto_copy_var
        )
        self.auto_copy_checkbox.grid(row=5, column=0, columnspan=2, pady=(0, 10))
        
        # Статус бар
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(
            main_frame,
            textvariable=self.status_var,
            relief="sunken",
            anchor="w"
        )
        status_bar.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        # Настройка веса строк и столбцов
        main_frame.columnconfigure(0, weight=1)
        password_frame.columnconfigure(0, weight=1)
    
    def toggle_password_visibility(self):
        """Переключает видимость пароля"""
        if self.show_password.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")
    
    def generate_password(self):
        """Генерирует новый пароль"""
        try:
            # Генерируем пароль
            self.current_password = generate_password()
            
            # Отображаем пароль
            self.password_entry.delete(0, tk.END)
            self.password_entry.insert(0, self.current_password)
            
            # Активируем кнопку копирования
            self.copy_btn.config(state="normal")
            
            # Обновляем статус
            self.status_var.set("Password generated successfully")
            
            # Автокопирование если включено
            if self.auto_copy_var.get():
                self.copy_password()
            
            logger.info("Пароль сгенерирован")
            
        except Exception as e:
            self.status_var.set(f"Error: {str(e)}")
            logger.error(f"Ошибка при генерации пароля: {e}")
            messagebox.showerror("Error", f"Failed to generate password: {e}")
    
    def copy_password(self):
        """Копирует текущий пароль в буфер обмена"""
        if not self.current_password:
            messagebox.showwarning("Warning", "No password to copy!")
            return
        
        try:
            success = copy_to_clipboard(self.current_password)
            
            if success:
                self.status_var.set("Password copied to clipboard!")
                logger.info("Пароль скопирован в буфер")
                
                # Визуальная индикация (меняем текст кнопки на 1 секунду)
                original_text = self.copy_btn.cget("text")
                self.copy_btn.config(text="Copied!")
                self.root.after(1000, lambda: self.copy_btn.config(text=original_text))
            else:
                self.status_var.set("Failed to copy password")
                messagebox.showerror("Error", "Failed to copy password to clipboard")
                
        except Exception as e:
            self.status_var.set(f"Error: {str(e)}")
            logger.error(f"Ошибка при копировании: {e}")
            messagebox.showerror("Error", f"Failed to copy password: {e}")
    
    def on_closing(self):
        """Обработчик закрытия окна"""
        logger.info("Закрытие приложения")
        self.root.destroy()


def create_window() -> tk.Tk:
    """
    Создаёт и возвращает главное окно приложения.
    
    Returns:
        Корневое окно tkinter с настроенным интерфейсом
        
    Example:
        >>> root = create_window()
        >>> root.mainloop()
    """
    root = tk.Tk()
    PasswordGeneratorWindow(root)
    return root


if __name__ == "__main__":
    # Тестирование модуля
    print("=== Запуск GUI окна ===")
    
    root = create_window()
    root.mainloop()
