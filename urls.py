class ApiUrls:
    """Класс для хранения URL-адресов API Stellar Burgers."""
    
    # Базовый URL
    BASE_URL = 'https://stellarburgers.education-services.ru'
    
    # Эндпоинты для работы с пользователями
    REGISTER = f'{BASE_URL}/api/auth/register'
    LOGIN = f'{BASE_URL}/api/auth/login'
    LOGOUT = f'{BASE_URL}/api/auth/logout'
    TOKEN_REFRESH = f'{BASE_URL}/api/auth/token'
    USER = f'{BASE_URL}/api/auth/user'
    
    # Эндпоинты для работы с заказами и ингредиентами
    ORDERS = f'{BASE_URL}/api/orders'
    INGREDIENTS = f'{BASE_URL}/api/ingredients'
    ORDERS_ALL = f'{BASE_URL}/api/orders/all'
    
    # Эндпоинты для восстановления пароля
    PASSWORD_RESET = f'{BASE_URL}/api/password-reset'
    PASSWORD_RESET_RESET = f'{BASE_URL}/api/password-reset/reset'


# Простые переменные для удобного импорта
REGISTER_URL = ApiUrls.REGISTER
LOGIN_URL = ApiUrls.LOGIN
LOGOUT_URL = ApiUrls.LOGOUT
TOKEN_REFRESH_URL = ApiUrls.TOKEN_REFRESH
USER_URL = ApiUrls.USER

ORDERS_URL = ApiUrls.ORDERS
INGREDIENTS_URL = ApiUrls.INGREDIENTS
ORDERS_ALL_URL = ApiUrls.ORDERS_ALL

PASSWORD_RESET_URL = ApiUrls.PASSWORD_RESET
PASSWORD_RESET_RESET_URL = ApiUrls.PASSWORD_RESET_RESET

BASE_URL = ApiUrls.BASE_URL

