import sqlite3
import random
from datetime import datetime

conn = sqlite3.connect("enchantments.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT,
    action TEXT,
    result TEXT,
    timestamp TEXT
)
""")
conn.commit()
ENCHANTMENTS = [
    {"name": "Огненный урон", "damage": 10, "crit_damage": 5},
    {"name": "Ледяной удар", "accuracy": 10},
    {"name": "Критический усилитель", "crit_chance": 5, "crit_damage": 15},
    {"name": "Прочность", "durability": 20},
    {"name": "Меткость", "accuracy": 15}
]
class Weapon:
    def __init__(self, name, damage, crit_damage, crit_chance, accuracy, durability):
        self.name = name
        self.damage = damage
        self.crit_damage = crit_damage
        self.crit_chance = crit_chance
        self.accuracy = accuracy
        self.durability = durability

    def show_stats(self):
        print(f"\n Характеристики {self.name}:")
        print(f"Урон: {self.damage}")
        print(f"Крит. урон: {self.crit_damage}")
        print(f"Шанс крита: {self.crit_chance}%")
        print(f"Меткость: {self.accuracy}")
        print(f"Прочность: {self.durability}")
def create_weapon():
    name = input("Введите название оружия: ")

    choice = input("Случайные характеристики? (y/n): ")

    if choice.lower() == "y":
        return Weapon(
            name,
            random.randint(10, 50),
            random.randint(10, 50),
            random.randint(1, 30),
            random.randint(50, 100),
            random.randint(50, 100)
        )
    else:
        return Weapon(
            name,
            int(input("Урон: ")),
            int(input("Крит. урон: ")),
            int(input("Шанс крита (%): ")),
            int(input("Меткость: ")),
            int(input("Прочность: "))
        )
def log_event(item_name, action, result):
    cursor.execute("""
    INSERT INTO history (item_name, action, result, timestamp)
    VALUES (?, ?, ?, ?)
    """, (item_name, action, result, datetime.now().isoformat()))
    conn.commit()

def enchant_weapon(weapon):
    enchant = random.choice(ENCHANTMENTS)
    print(f"\n Попытка зачарования: {enchant['name']}")

    chance = random.random()

    if chance < 0.6:
        for key, value in enchant.items():
            if hasattr(weapon, key):
                setattr(weapon, key, getattr(weapon, key) + value)

        print("Успех! Характеристики улучшены.")
        log_event(weapon.name, enchant["name"], "success")

    elif chance < 0.9:
        print("Неудача. Ничего не произошло.")
        log_event(weapon.name, enchant["name"], "fail")

    else:
        print("Оружие сломано!")
        log_event(weapon.name, enchant["name"], "destroyed")
        return None

    return weapon
def main():
    weapon = create_weapon()
    weapon.show_stats()

    while weapon:
        choice = input("\n Попробовать зачаровать? (y/n): ")
        if choice.lower() != "y":
            break

        weapon = enchant_weapon(weapon)

        if weapon:
            weapon.show_stats()

    print("\n История сохранена в базе enchantments.db")


if __name__ == "__main__":
    main()