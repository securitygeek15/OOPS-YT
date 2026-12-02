from abc import ABC, abstractmethod
class Fighter(ABC):
    def __init__(self,name,age,weight,nationality,division):
        self.name = name
        self.age = age
        self.weight = weight
        self.nationality = nationality
        self.division = division
        self.__wins = 0 # encapsulation
        self.__losses = 0 # encapsulation
        

    def introduce(self):
        print(f"Hey , Im {self.name} and I fight in the {self.division} division.")

    def update_weight(self, new_weight: int):
        if type(new_weight) is not int:
            raise TypeError("Weight must be an integer.")
        if new_weight <= 0:
            raise ValueError("Weight must be greater than zero.")
        elif new_weight < 100:
            raise ValueError("Weight must be at least 100 pounds.")
        self.weight = new_weight

    def add_win(self):
        self.__wins += 1

    def add_loss(self):
        self.__losses += 1


    def get_record(self):
        return f"{self.__wins} wins and {self.__losses} losses"

    @property
    def wins(self):
        return self.__wins

    
    @property
    def losses(self):
        return self.__losses

    @abstractmethod
    def fight(self):
        pass

class Champion(Fighter):
   def __init__(self, name, age, weight,nationality,division, title):
        super().__init__(name, age, weight,nationality,division)
        self.title = title

   def introduce(self):
           print(f"Hey , Im {self.name} and I fight in the {self.division} division. I am the current champion.")
   def defend_title(self):
       print(f"{self.name} is defending the {self.title} title.")

   def fight(self):
       print(f"{self.name} is entering the octagon to defend their title.")

class Rookie(Fighter):
    def __init__(self, name, age, weight,nationality,division,experience_level):
        super().__init__(name, age, weight,nationality,division)
        self.experience_level = experience_level

    def introduce(self):
            print(f"Hey , Im {self.name} and I fight in the {self.division} division. I am a rookie fighter.")

    def train(self):
        print(f"{self.name} is training to improve their skills.")

    def fight(self):
        print(f"{self.name} is entering the octagon for their first fight.")


champion1 = Champion(
    "Jon Jones", 33, 205, "American",
    "Heavyweight", "UFC Heavyweight"
)

rookie1 = Rookie(
    "New Fighter", 22, 155, "American",
    "Lightweight", "Beginner"
)

champion1.defend_title()
rookie1.train()
champion1.fight()
rookie1.fight()