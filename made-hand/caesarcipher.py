"""
Caesar Cipher

Authirzor: Aaron Hou 

Date : 2025 12 17 
"""

try: 
    import pyperclip 
except ImportError:
    pass 
SYMBOLS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
NUMBERS = "12334567890"

while True:
    print("Do you want to (e)ncrypt or (d)ecrypt?")
    respond = input("> ").lower()
    if respond.startswith("e"):
        mode = "encrypt" 
        break 
    elif respond.startswith("d"):
        mode = "decrypt"
        break 
    print("please enter encrypt or decrypt")



while True: 
    print(f"Please enter the key( 0 to {len(SYMBOLS) -1 }) to use. ")
    key = input("> ")
    if not key.isdecimal():
        continue
    elif 0 <= int(key) < len(SYMBOLS):
        break
    

print('Enter the message to {}.'.format(mode))
messages = input("> ").upper()

translator = " "


for char in messages:
    if char in SYMBOLS:
        num = SYMBOLS.find(char) 
        if mode == "encrypt":
            num = (num + int(key) ) % len(SYMBOLS)
        elif mode == "decrypt":
            num = (num - int(key)) % len(SYMBOLS)
        translator += SYMBOLS[num]
    elif char in NUMBERS:
        num = NUMBERS.find(char) 
        if mode == "encrypt":
            num = (num + int(key) ) % len(NUMBERS)
        elif mode == "decrypt":
            num = (num - int(key)) % len(NUMBERS)
        translator += NUMBERS[num]
    else:
        translator += char 
print(f">{translator}")


   
try:
    pyperclip.copy(translated)
    print('Full {}ed text copied to clipboard.'.format(mode))
except:
    pass   
        
        
