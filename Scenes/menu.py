import os

run = True
menu = True 
play = False
tutorial= False

HP = 45 #Subject to change
ATK = 7 #Subject to change

def clear():
    os.system("cls")

def save():
    dic  = [name, str(HP), str(ATK)]
    with open("load.txt", 'w') as f:
        for item in dic:
            f.write(f'{item}\n')

def load():
    dic = []
    with open("load.txt","r") as f:
        for line in f:
            dic.append(line.strip())
    return dic

while run:
    while menu:
        clear()
        print("1. New Game")
        print("2. Load Game")
        print("3. Tutorial")
        print("4. Quit Game")

        if tutorial:        #This whole thing needs to be changed...we need to add some rules that will pop up
            print("How to Play")
            tutorial = False
            choice = ""
            input (" > ")
        else:
            choice = input (" # ")

        if choice == "1":
            clear()
            name= input("# What is your name? ")
            menu = False
            play = True
        elif choice == "2":
            name, HP_text, ATK_text = load()
            HP = int(HP_text)
            ATK = int(ATK_text)
            clear()
            input ("> ")
            menu = False
            play = True
        elif choice == "3":
            tutorial = True
        elif choice == "4":
            quit()

    while play:
        print(name)
        save()    #autosave

        destination = input(" # ")

        if destination == "0":
            play = False
            menu = True
            save()