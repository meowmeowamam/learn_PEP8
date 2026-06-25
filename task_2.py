class UserData:
    """Класс для хранения данных пользователя."""
    def __init__(self, name, age):
        self.user_name = name
        self.age = age

    def print_info(self):
        """Выводит информацию о пользователе."""
        return f"User: {self.user_name}, Age: {self.age}"


def process_data(data_list):
    """Обрабатывает список пользователей и возвращает имена взрослых."""
    result = []
    for item in data_list:
        if item.age > 18:
            result.append(item.user_name.upper())
    return result
