from game import Game


def main():
    """Точка входа в игру"""
    
    print("Введите имя вашего героя: ", end="")
    player_name = input().strip()
    
    if not player_name:
        player_name = "Герой"
    
    game = Game(player_name=player_name, computer_name="Терминатор")
    game.start()


if __name__ == "__main__":
    main()