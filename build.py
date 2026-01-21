"""
Скрипт для упаковки приложения в .exe файл с помощью PyInstaller

Использование:
    python build.py [--clean] [--upx] [--noupx]
    
Опции:
    --clean    Удалить временные файлы после сборки
    --upx      Использовать UPX сжатие (по умолчанию)
    --noupx    Не использовать UPX сжатие
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


# Конфигурация сборки
APP_NAME = "InstantPasswordGen"
MAIN_SCRIPT = "src/main.py"
ICON_PATH = "assets/icon.ico"
DIST_DIR = "dist"
BUILD_DIR = "build"
SPEC_FILE = f"{APP_NAME}.spec"


def check_pyinstaller():
    """Проверяет наличие PyInstaller"""
    try:
        result = subprocess.run(
            ["pyinstaller", "--version"],
            capture_output=True,
            text=True,
            check=True
        )
        print(f"✓ PyInstaller найден: {result.stdout.strip()}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ PyInstaller не найден")
        print("Установите PyInstaller: pip install pyinstaller")
        return False


def clean_build():
    """Удаляет временные файлы сборки"""
    dirs_to_remove = [BUILD_DIR, DIST_DIR]
    files_to_remove = [SPEC_FILE]
    
    for dir_path in dirs_to_remove:
        if os.path.exists(dir_path):
            shutil.rmtree(dir_path)
            print(f"✓ Удалена директория: {dir_path}")
    
    for file_path in files_to_remove:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"✓ Удалён файл: {file_path}")


def build_exe(use_upx=True):
    """
    Собирает .exe файл
    
    Args:
        use_upx: Использовать UPX сжатие
    """
    # Проверяем наличие PyInstaller
    if not check_pyinstaller():
        return False
    
    # Проверяем наличие основного скрипта
    if not os.path.exists(MAIN_SCRIPT):
        print(f"✗ Скрипт не найден: {MAIN_SCRIPT}")
        return False
    
    # Формируем команду PyInstaller
    cmd = [
        "pyinstaller",
        "--onefile",           # Один .exe файл
        "--windowed",          # Без консольного окна
        "--name", APP_NAME,    # Имя выходного файла
    ]
    
    # Добавляем иконку если существует
    if os.path.exists(ICON_PATH):
        cmd.extend(["--icon", ICON_PATH])
        print(f"✓ Используется иконка: {ICON_PATH}")
    else:
        print(f"⚠ Иконка не найдена: {ICON_PATH}")
    
    # Добавляем опцию UPX
    if use_upx:
        cmd.append("--clean")  # Очистка кэша перед сборкой
        print("✓ Используется UPX сжатие")
    else:
        cmd.append("--noupx")
        print("✓ UPX сжатие отключено")
    
    # Добавляем основной скрипт
    cmd.append(MAIN_SCRIPT)
    
    print("\n" + "=" * 50)
    print("Запуск сборки...")
    print("=" * 50 + "\n")
    
    # Запускаем сборку
    try:
        result = subprocess.run(cmd, check=True)
        
        print("\n" + "=" * 50)
        print("Сборка завершена успешно!")
        print("=" * 50 + "\n")
        
        # Показываем путь к .exe файлу
        exe_path = os.path.join(DIST_DIR, f"{APP_NAME}.exe")
        if os.path.exists(exe_path):
            file_size = os.path.getsize(exe_path) / (1024 * 1024)  # MB
            print(f"✓ .exe файл создан: {exe_path}")
            print(f"✓ Размер файла: {file_size:.2f} MB")
            print(f"\nДля запуска: {exe_path}")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Ошибка при сборке: {e}")
        return False


def main():
    """Главная функция скрипта"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Скрипт для упаковки Instant Password Generator в .exe"
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Удалить временные файлы после сборки"
    )
    parser.add_argument(
        "--upx",
        action="store_true",
        default=True,
        help="Использовать UPX сжатие (по умолчанию)"
    )
    parser.add_argument(
        "--noupx",
        action="store_true",
        help="Не использовать UPX сжатие"
    )
    
    args = parser.parse_args()
    
    # Определяем использовать UPX или нет
    use_upx = args.upx and not args.noupx
    
    # Собираем .exe
    success = build_exe(use_upx=use_upx)
    
    # Очищаем временные файлы если нужно
    if success and args.clean:
        print("\nОчистка временных файлов...")
        clean_build()
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
