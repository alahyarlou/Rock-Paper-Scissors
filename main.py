import random

USER_CHOICES = ("rock", "paper", "scissor")


def get_user_input():
    choice = input("pick your choice:(rock,paper,scissor) ")

    while choice not in USER_CHOICES:
        choice = input("pick your choice:(rock,paper,scissor) ")

    return choice


def get_pc_input():
    return random.choice(USER_CHOICES)


def determine_winner(user_input, pc_input):
    if user_input == pc_input:
        print("== DRAW! ==")
    elif (
        (user_input == "rock" and pc_input == "scissor")
        or (user_input == "scissor" and pc_input == "paper")
        or (user_input == "paper" and pc_input == "rock")
    ):
        print("== User Won! ==")
    else:
        print("== Computer(PC) Won! ==")



if __name__ == '__main__':
    answer = "y"

    while answer == "y":
        determine_winner(get_user_input(), get_pc_input())

        answer = input("Do you want to continue?(y/n)")
