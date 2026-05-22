class UserData:
    # Сообщения об ошибках
    USER_ALREADY_EXISTS_ERROR = "User already exists"
    REQUIRED_FIELDS_ERROR = "Email, password and name are required fields"
    UNAUTHORIZED_ERROR = "email or password are incorrect"
    UPDATE_UNAUTHORIZED_ERROR = "You should be authorised"


class OrderData:
    # ID ингредиентов будут получены динамически через запрос к API
    INGREDIENT_IDS = {
        "valid": [],  # будут заполнены в фикстуре
        "invalid": ["invalid_hash_1", "invalid_hash_2"],
    }
    INGREDIENTS_REQUIRED_ERROR = "Ingredient ids must be provided"

    
