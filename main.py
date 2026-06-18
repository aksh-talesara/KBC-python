import questions as qu

start= (input("Hello welcome to KBC! \nThere will be 5 questions each of 1000rs \nSo before we start may I know your name?"))
def restart():
    print(f"So {start.capitalize()} here is your first question!!\n ")
restart()
qu.match()

def choice():
    exit = input("Do you want to play again? (Enter \"Y/Yes\" to restart or enter any other key to exit)")
    if exit.lower()=="y":
        restart()
        qu.match()  # In future this will be changed to another set of questions
    elif exit.lower()=="yes":
        restart()
        qu.match()
        choice()
    
    else:
        print("Thank you for playing with us")
choice()