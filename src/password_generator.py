"""
Модуль генерации криптографически безопасных паролей
"""

import secrets
import string
import logging

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Набор символов для генерации паролей
CHARSET = string.ascii_letters + string.digits + '#$%&+<=>?@'

# Длина пароля по умолчанию
DEFAULT_PASSWORD_LENGTH = 10


def generate_password(length: int = DEFAULT_PASSWORD_LENGTH) -> str:
    """
    Генерирует криптографически безопасный пароль заданной длины.
    
    Args:
        length: Длина пароля (по умолчанию 10)
        
    Returns:
        Сгенерированный пароль
        
    Raises:
        ValueError: Если длина меньше 1 или больше 100
        
    Example:
        >>> generate_password(10)
        'aB3#xK9$&mP'
    """
    if length < 1:
        raise ValueError("Длина пароля должна быть не менее 1 символа")
    if length > 100:
        raise ValueError("Длина пароля не должна превышать 100 символов")
    
    try:
        # Используем secrets.choice для криптографически безопасной генерации
        password = ''.join(secrets.choice(CHARSET) for _ in range(length))
        logger.info(f"Сгенерирован пароль: {password[:3]}*** (длина: {length})")
        return password
    except Exception as e:
        logger.error(f"Ошибка при генерации пароля: {e}")
        raise


def get_charset_info() -> dict:
    """
    Возвращает информацию о наборе символов.
    
    Returns:
        Словарь с информацией о наборе символов
        
    Example:
        >>> get_charset_info()
        {'lowercase': 26, 'uppercase': 26, 'digits': 10, 'special': 10, 'total': 72}
    """
    return {
        'lowercase': len(string.ascii_lowercase),
        'uppercase': len(string.ascii_uppercase),
        'digits': len(string.digits),
        'special': len('#$%&+<=>?@'),
        'total': len(CHARSET)
    }


def calculate_entropy(length: int = DEFAULT_PASSWORD_LENGTH) -> float:
    """
    Вычисляет энтропию пароля в битах.
    
    Args:
        length: Длина пароля
        
    Returns:
        Энтропия в битах
        
    Example:
        >>> calculate_entropy(10)
        61.4
    """
    charset_size = len(CHARSET)
    entropy = length * (charset_size.bit_length() - 1)
    return round(entropy, 1)


if __name__ == "__main__":
    # Тестирование модуля
    print("=== Тестирование генератора паролей ===\n")
    
    print(f"Информация о наборе символов: {get_charset_info()}")
    print(f"Энтропия пароля длиной 10: {calculate_entropy(10)} бит\n")
    
    print("Примеры сгенерированных паролей:")
    for i in range(5):
        password = generate_password()
        print(f"{i+1}. {password}")
