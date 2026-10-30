import random

def play_powerball():
    numbers=[]
    while len(numbers)<5:
        rannumb=random.randint(1, 69)
        if rannumb not in numbers:
            numbers.append(rannumb)
    numbers.sort()
    print('Powerball ',numbers)
def play_mega_millions():
    numbers=[]
    while len(numbers)<5:
        rannumb=random.randint(1, 70)
        if rannumb not in numbers:
            numbers.append(rannumb)
    numbers.sort()
    print('Mega Millions ',numbers)
def play_lucky_day():
    numbers=[]
    while len(numbers)<5:
        rannumb=random.randint(1, 45)
        if rannumb not in numbers:
            numbers.append(rannumb)
    numbers.sort()
    print('Lucky Day Lotto ',numbers)
    
def play_lotto():
    numbers=[]
    while len(numbers)<6:
        rannumb=random.randint(1, 52)
        if rannumb not in numbers:
            numbers.append(rannumb)
    numbers.sort()
    print('Lotto ',numbers)

def main(): 
    z=1
    while z==1:
        print('1. Powerball')
        print('2. Mega Million')
        print('3. Lucky Day lotto')
        print('4. Lotto')
        print('\n','9. Quit')
        ans=int(input('Enter the number of the Lotto: '))
        if ans==1:
            play_powerball()
            enter=input('Hit enter key to return to menu')
        elif ans==2:
            play_mega_millions()
            enter=input('Hit enter key to return to menu')
        elif ans==3:
            play_lucky_day()
            enter=input('Hit enter key to return to menu')
        elif ans==4:
            play_lotto()
            enter=input('Hit enter key to return to menu')
        elif ans==9:
            break
        else:
            print('Invalid game number')
            enter=input('Hit enter key to return to menu')
        


            
main()