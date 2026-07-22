class Hero:
    """Класс героя для битвы"""
    
    def __init__(self, name, health=100, attack_power=20):
        self.name = name
        self.health = health
        self.attack_power = attack_power
    
    def attack(self, other):
        """Атакует другого героя, отнимая здоровье"""
        other.health -= self.attack_power
        print(f"{self.name} атакует {other.name} и наносит {self.attack_power} урона!")
    
    def is_alive(self):
        """Проверяет, жив ли герой"""
        return self.health > 0
    
    def __str__(self):
        return f"{self.name} (HP: {max(0, self.health)})"