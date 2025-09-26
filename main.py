import random

dict={
    "iron man":104,
    "hulk":100,
    "captian america":103,
    "thor":102,
    "black widow":80,
    "shield":22,

}
def check_answer(user_guess,a_value,b_value):
    if (a_value>b_value and user_guess=="a") or (b_value>a_value and user_guess=="b"):
        return True
    else:
        return False

score=0
game_should_continue=True
name2=random.choice(list(dict.keys()))

while game_should_continue:
    name=name2
    name2 = random.choice(list(dict.keys()))
    if name==name2:
        name2=random.choice(list(dict.keys()))

    print("WELCOME TO HIGHER AND LOWER GAME ")
    print(f"Choice A: {name}")
    print("VS")
    print(f"choice B: {name2}")

    guess=input("Who has More Power? Type 'A' or 'B'").lower()

    print("\n" *10)
    

    a_power_value=dict[name]
    b_power_value=dict[name2]


    is_correct=check_answer(guess,a_power_value,b_power_value)

    if is_correct:
        score+=1
        print(f"You are right! current score is:{score}")
    else:
        print(f"You are wrong! your total score is:{score}")
        game_should_continue=False
