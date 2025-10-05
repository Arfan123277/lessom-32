import random
 
class fruitquiz:
    def __init__(self):
        self.fruits={"apple":"red",
                      "banana":"yellow",
                      "grape":"purple",
                      "watermelon":"green",
                      "orange":"orange",
                      "kiwi":"green",
                        "blueberry":"blue", 
                        "strawberry":"red",
                        "mango":"yellow",   
                        "peach":"pink"}
        
    def quiz (self):
        while True:
            fruit,color=random.choice(list(self.fruits.items()))
            print(f"What is the color of {fruit}?")
            user_answer=input()

            if user_answer.lower()==color:
                print("correct answer")
            else:
                print("wrong answer")

            option=input("enter 0,if you want TO PLAY AGAIN otherwise enter 1")

print("Welcome to fruit quiz")
fq=fruitquiz()
fq.quiz() 