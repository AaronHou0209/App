import tkinter as tk 
import math
import cmath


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

# set up the color vairable 
color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"


# input the windows, window's title, window's size

window = tk.Tk()
window.title("Calculator")



window.resizable(False, False)

#build the frame and label to show the button 

frame = tk.Frame(window)
frame.rowconfigure(0, weight = 0)
frame.rowconfigure(1, weight = 1)

# the main number
label = tk.Label(frame, text = "0",font = ("Arial", 30, "bold"), foreground = color_white, background = color_black, anchor = "e",width= col_count)
label.grid(row = 1, column = 0, columnspan = col_count, sticky = "nswe")

# for opratoring 
sub_label = tk.Label(frame, text= None, font = ("Arial", 12,"bold"), foreground = "#D3D3D3", background = color_black, anchor ="e")
sub_label.grid(row = 0, column = 0, columnspan = col_count, sticky ="we" )




# set up the button 

    
for row in range(row_count):
    for column in range(col_count):
        value = button_values[row][column]
        button = tk.Button(frame, text = value, font = ("Arial", 20) ,width = col_count -1 ,  height = 1 ,command = lambda value=value: button_clicked(value))
        if value in top_symbols:
            button.config(background = color_light_gray, foreground = color_white)
        elif value in right_symbols:
            button.config(background = color_orange, foreground = color_white)
        else: 
            button.config(background = color_black, foreground = color_white)
            
        button.grid(row = row + 2, column = column, sticky= "nswe")



frame.pack()
        
# make function to process operator

A = None
B = None 
C = None 
operator = None 

def clear_all():
    global A,B, operator
    A = None 
    operator = None 
    B = None 

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def button_clicked(value):
    global top_symbols, right_symbols, A, B, operator
    
       
    
    if value in top_symbols:
        if value == "AC" :
            clear_all()
            label["text"] = "0"
            sub_label["text"] =  ""
        elif value == "+/-":
           if label["text"] == "0":
               pass
           else:
               result = float(label["text"]) * -1 
               label["text"] = remove_zero_decimal(result)
        else:
            if label["text"] == "0":
                pass 
            else: 
                result = float(label["text"]) / 100 
                label["text"] = remove_zero_decimal(result)
    elif value in right_symbols:
        
        if value == "=":
            if operator is not None and A is not None:
                numA = float(A)
                B = label["text"] 
                numB = float(B)
                
                if operator == "+":
                    C = round(numA + numB, 5)
                    label["text"] = remove_zero_decimal(C)
                    sub_label["text"] = ""
                    operator,A, B = None, None,None
                elif operator == "x":
                    C = round(numA * numB, 5)
                    label["text"] = remove_zero_decimal(C)
                    sub_label["text"] = ""
                    operator,A, B = None, None,None
                elif operator == "-":
                    C = round(numA - numB, 5)
                    label["text"] = remove_zero_decimal(C)
                    sub_label["text"] = ""
                    operator,A, B = None, None,None
                elif operator == "÷":
                    if float(numB) == 0:
                        label["text"] = "Can't deivied by Zero"
                        sub_label["text"] = ""
                    else:
                        C = round(numA / numB, 5)
                        label["text"] = remove_zero_decimal(C)
                        sub_label["text"] = ""
                        operator,A, B = None, None,None 
         
                   
            
                
                        
        elif value in "÷x-+":
            if A is None:
                A = label["text"] 
                operator = value 
                label["text"]  = "0"
                sub_label["text"] = A + operator
            else :
                operator = value
                sub_label["text"] = A + value 
    
    
        
            
        
    else:
        if  value == "." :
            if "." not in label["text"]:
                label["text"] += "."
        elif value in "0123456789" :
            if label["text"] == "0" :
                label["text"] = value
            else:
                label["text"] += value
        elif value == "√":
            if float(label["text"]) > 0:
                result = round(math.sqrt(float(label["text"])),5)
                label["text"] = remove_zero_decimal(result)
            else:
                result =round(cmath.sqrt(float(label["text"])),5)    
                label["text"] = str(result)




window.update_idletasks() 
window.geometry(f"+{int((window.winfo_screenwidth() - window.winfo_width()) / 2)}+{int((window.winfo_screenheight() - window.winfo_height()) / 2)}")

# keep the window on 
window.mainloop()