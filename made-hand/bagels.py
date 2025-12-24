"""
Bagels Game : to guess three numbers 

Authorizer: Aaron Hou 
Date : 16 Dec 2025 

  Pico         One digit is correct but in the wrong position.
  Fermi        One digit is correct and in the right position.
  Bagels       No digit is correct.
"""
import random





# to make the random long nubmer 
lenNumber = random.randint(2,4)

number = str(random.randint( 10 ** (lenNumber -1 ), 10 ** lenNumber -1 ))
print(number)

print("Bagels, a deductive logic game.")
print(f'I am thinkiing of a {lenNumber}-digit nubmer. Try to guess it is ')
print("Here are some clus:")
print("  Pico : One digit is correct but in the wrong position.")
print("  Fermi : One digit is correct and in the right position.")
print("  Bagels : No digit is correct.")
print("I have thought up a number to get it.")
print("You have 10 guesses to get it.")




def match_number():
    answer = input("> ")
    pico = 0 
    fermi = 0
    #Detect the long of the answer 
    if len(answer) == len(number):
        if answer == number:
            return True 
        else: 
            for k in range(lenNumber):
                if answer[k] == number[k]:
                    fermi += 1 
                elif answer[k] in number and answer[k] != number[k]:
                    pico +=1 
            if fermi != 0: 
                print(" ".join(["Fermi"] * fermi))
            elif pico != 0: 
                print(" ".join(["Pico"] * pico))
            else:
                print("Bagels")
    elif not answer.isdigit():
        print("Please enter nubmer")
    else:
        print(f"Please enter {lenNumber}-digital number")
    
    
    
count = 1
while count <= 10 :
    print(f"Guess #{count}")
    result = match_number()
    count +=1 
    if result == True:
        print("You got it !!")
        break
    elif count == 11 :
        print(f"You are loser, the number is {number}")
        
    

    
    
    