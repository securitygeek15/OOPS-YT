from fighter import Champion, Rookie
from fight import Fight


champion1 = Champion("Jon Jones", 34, 205, "USA", "Light Heavyweight", "UFC Light Heavyweight Champion")
Rookie1 = Rookie("New Fighter", 22, 155, "USA", "Lightweight", "Beginner")
fight1 = Fight(champion1, Rookie1)
fight1.start_fight()
fight1.declare_winner(champion1)
print(champion1.get_record())
print(Rookie1.get_record())
