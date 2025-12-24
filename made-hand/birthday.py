"""
Birthdays percentages  

Authorizer: Aaron Hou 
Date : 16 Dec 2025 
"""

import datetime, random 
from collections import Counter




def random_dates():
    month = random.randint(1,12)
    
    day_in_31 = [1,3,5,7,8,10,12]
    day_in_30 = [4,6,9,11]
    if month in day_in_31:
        day = random.randint(1,31)
    elif month in day_in_30:
        day = random.randint(1,30)
    else:
        day = random.randint(1,28)
    return month, day
def generate_birthdays(numberofbirthdays):
    birthdays = []
    for i in range(numberofbirthdays):
        month, day = random_dates()
        MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')
        birthdays.append((f'{MONTHS[month -1 ]} {day}'))
        
    return birthdays  
    
def match_detect():
    counts = Counter(birthdays)
    mathes = 0 
    for frq in counts.values():
        if frq > 1 :
            mathes += 1
    return mathes > 0 


print("Hi, I'm the fuuny robot to design for calculor how percnetage of ppl r match their birthday in the same group.")
print("You can call me Ayo")

try:
    numberofbirthdays = int(input("How many birthdays shall I generate? ")) 
except ValueError: 
    print("Please enter a number!!") 
    exit() 
    
    
birthdays = generate_birthdays(numberofbirthdays)     
print(f'Here are {numberofbirthdays} birthdays:')
print(", ".join(birthdays))

print("----------------------------------")
print(f'Generating 10000 times of {numberofbirthdays} ppl group')

total_matches = 0 
for i in range(10000):
    birthdays = generate_birthdays(numberofbirthdays)
    if match_detect() is True :
        total_matches += 1 

percentage = (total_matches / 10000) * 100 
print(f"{percentage:.2f}% of people share a birthday in {numberofbirthdays} group in 10000 times .")

