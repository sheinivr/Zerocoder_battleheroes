from hero import Hero
import time


class Game:
    """Класс игры Битва героев"""
    
    def __init__(self, player_name="Игрок", computer_name="Компьютер"):
        self.player = Hero(player_name)
        self.computer = Hero(computer_name)
        self.round = 1
    
    def _print_status(self):
        """Выводит текущее состояние героев"""
        print(f"\n--- Раунд {self.round} ---")
        print(f"{self.player}")
        print(f"{self.computer}")
        print("-" * 30)
    
    def _player_turn(self):
        """Ход игрока"""
        print(f"\n⚔️ Ход {self.player.name}!")
        self.player.attack(self.computer)
        print(f"У {self.computer.name} осталось {max(0, self.computer.health)} здоровья.")
    
    def _computer_turn(self):
        """Ход компьютера"""
        print(f"\n💻 Ход {self.computer.name}!")
        self.computer.attack(self.player)
        print(f"У {self.player.name} осталось {max(0, self.player.health)} здоровья.")
    
    def start(self):
        """Запускает игру"""
        print("=" * 40)
        print("⚔️  БИТВА ГЕРОЕВ  ⚔️")
        print("=" * 40)
        print(f"\n{self.player.name} vs {self.computer.name}")
        print("Да начнётся битва!\n")
        
        time.sleep(1)
        
        # Игровой цикл
        while self.player.is_alive() and self.computer.is_alive():
            self._print_status()
            
            # Ход игрока
            self._player_turn()
            
            if not self.computer.is_alive():
                break
            
            # Небольшая пауза между ходами
            time.sleep(0.5)
            
            # Ход компьютера
            self._computer_turn()
            
            time.sleep(0.5)
            
            self.round += 1
        
        # Объявление победителя
        print("\n" + "=" * 40)
        print("🏆  БИТВА ОКОНЧЕНА!  🏆")
        print("=" * 40)
        
        if self.player.is_alive():
            print(f"\n🎉 {self.player.name} одерживает победу!")
            print(f"Оставшееся здоровье: {self.player.health}")
        else:
            print(f"\n💀 {self.computer.name} одерживает победу!")
            print(f"Оставшееся здоровье: {self.computer.health}")
        
        print(f"\nВсего раундов: {self.round}")
        print("\nСпасибо за игру!")