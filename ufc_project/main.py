from fighter import Champion, Rookie
from fight import Fight


if __name__ == "__main__":
    champion1 = Champion("Jon Jones", 34, 205, "USA", "Light Heavyweight", "UFC Light Heavyweight Champion")
    rookie1 = Rookie("New Fighter", 22, 155, "USA", "Lightweight", "Beginner")
    fight1 = Fight(champion1, rookie1)
    fight1.start_fight()
    fight1.declare_winner(champion1)
    print(champion1.get_record())
    print(rookie1.get_record())
