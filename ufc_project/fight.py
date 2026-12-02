class Fight:
    def __init__(self, fighter1, fighter2):
        self.fighter1 = fighter1
        self.fighter2 = fighter2

    def start_fight(self):
        print(f"The Fight Between {self.fighter1.name} and {self.fighter2.name} is about to begin!")


    def declare_winner(self, winner):
        if winner is self.fighter1:
            self.fighter1.add_win()
            self.fighter2.add_loss()
            print(f"{self.fighter1.name} wins the fight!")
        elif winner == self.fighter2:
            self.fighter2.add_win()
            self.fighter1.add_loss()
            print(f"{self.fighter2.name} wins the fight!")
        else:
            raise ValueError("Winner must be either fighter1 or fighter2.")