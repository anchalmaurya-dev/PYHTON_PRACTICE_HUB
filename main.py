from calculator import calculator
from number_guessing import number_guessing_game
from quiz import quiz_game
from unit_converter import unit_converter


def show_menu():
    print("\n=======PYTHON PRACTICE HUB=======")
print("1.calculator")
print("2.number guessing game")
print("3.quiz game")
print("4.unit converter")
print("5.exit")

def main():
    while True:
        show_menu()
        choice=input("enter your choice:")
        if choice=="1":
            calculator()
        elif choice=="2":
                
            number_guessing_game()
        elif choice=="3":
            quiz_game()
        elif choice=="4":
            unit_converter()
        elif choice=="5":
            print("thank you for using python practice hub")
            break
        else:
            print("invalid choice!Try again.")

if __name__=="__main__":
    main()

