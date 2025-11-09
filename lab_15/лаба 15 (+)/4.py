import pickle
from collections import namedtuple

# Создаем новый тип данных 'Toy'
Toy = namedtuple('Toy', ['name', 'price', 'age'])

# Создаем список игрушек
toys = [
    Toy(name="Конструктор Lego", price=2500, age="6+"),
    Toy(name="Кукла Барби", price=1800, age="3+"),
    Toy(name="Машинка Hot Wheels", price=700, age="4+")
]

# Запись данных в файл
with open("toys_data.pkl", "wb") as file:
    pickle.dump(toys, file)

# Чтение данных из файла
with open("toys_data.pkl", "rb") as file:
    loaded_toys = pickle.load(file)

# Выводим данные об игрушках
print("Данные об игрушках:")
for toy in loaded_toys:
    print("-" * 30)
    print(f"Название: {toy.name}")
    print(f"Цена: {toy.price} руб.")
    print(f"Возрастной диапазон: {toy.age}")
print("-" * 30)
