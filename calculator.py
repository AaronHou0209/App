'''
Topic : Calculator 

Authoriter : Aaron Hou
DateL 9 Dec 2025

'''
 
import tkinter as tk

# the buttons on the calculator 
button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]
right_symbols = ["÷", "x", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
col_count = len(button_values[0])


color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

#window setup 

window = tk.Tk() #create the window 
window.title("Calculator") # show the title of the app



window.resizable(False, False) # make users cant adjust the lenth & width of the app 

frame = tk.Frame(window) # set a frame variable
label = tk.Label(frame, text = "0", font= ("Arial", 45 ), background = color_black, foreground = color_white, anchor = "e", width = col_count)  #set a label variable

label.grid(row = 0, column = 0, columnspan = col_count, sticky = "we") # build a label 

for row in range(row_count):
    for column in range(col_count):
        value = button_values[row][column]
        button = tk.Button(frame, text = value, font = ("Arial", 45), width = col_count -1, height = 1, command = lambda value= value: button_clicked(value) )
        
        if value in top_symbols:
            button.config(foreground = color_black, background = color_light_gray)
        elif value in right_symbols : 
            button.config(foreground = color_white, background = color_orange)
        else:
            button.config(foreground = color_white, background = color_dark_gray)
        
        
        button.grid(row = row + 1, column = column)
        
frame.pack() # set the size of app 

#A+B, A-B, A*B, A/B
A = "0"
operator = None 
B = None 

def clear_all():
    global A,B, operator
    A = "0"
    operator = None 
    B = None 
    
def remove_zero_decimal(num):
    if num % 1 == 0 :
        num = int(num)
    return str(num)


def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator

    if value in right_symbols:
        if value =="=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)
                if operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif operator == "x":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif operator == "÷":
                    try : 
                        label["text"] = remove_zero_decimal(numA / numB)
                    except ZeroDivisionError: 
                        label.config(text = "Can't division Zero")
                    
        elif value in "+-x÷":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
                
            operator = value 
    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"
        elif value == "+/-":
            if label["text"] =="0":
                pass
            else:
                result = float(label["text"]) * -1 
                label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"]) / 100 
            label["text"] = remove_zero_decimal(result)
    else: # digits or .
        if value == ".":
            if value not in label["text"]:
                label["text"] += "."
        elif value in "0123456789":
            if label["text"] == "0": 
                label["text"] = value
            else: 
                label["text"] += value


window.update() #update window with the new size dimensions
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_widht = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_widht / 2 ) - (window_width / 2))
window_y = int((screen_height / 2 ) - (window_height / 2))

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")




window.mainloop() # keep the app open




