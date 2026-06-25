class Animal:
    """Базовый класс для животных."""
    def __init__(self, name, age, weight):
        """Инициализирует животное с именем, возрастом и весом."""
        self.name = name
        self.age = age
        self.weight = weight

    def eat(self, food):
        """Увеличивает вес животного на количество съеденной пищи."""
        self.weight += food
        return self.weight
    
    def info(self):
        """Выводит информацию о животном."""
        return f"{self.name}, {self.age} years, {self.weight} kg"


class Cat(Animal):
    """Класс для кошек, наследуется от Animal."""
    def __init__(self, name, age, weight, breed):
        """Инициализирует кошку с именем, возрастом, весом и породой."""
        super().__init__(name, age, weight)
        self.breed = breed

    def bark(self):
        """Выводит звук кошки."""
        return "MEOW!"
