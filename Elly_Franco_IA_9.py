# MIS 310 - Assignment 9
# Part A - Calculator

import tkinter as tk

# Create the main window
main_window = tk.Tk()
main_window.title("My_Calculator_GUI")
main_window.geometry("560x440")

# Global variables
expression = ""
input_text = tk.StringVar()


# Function for clicking buttons
def btn_click(item):
    global expression
    expression = expression + str(item)
    input_text.set(expression)


# Function to clear the calculator
def btn_clear():
    global expression
    expression = ""
    input_text.set("")


# Function to calculate the answer
def btn_equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except Exception:
        input_text.set("Error")
        expression = ""


# Create the input frame
input_frame = tk.Frame(
    main_window,
    width=312,
    height=50,
    bd=0,
    bg="grey"
)
input_frame.pack(side=tk.TOP)

# Create the input field
input_field = tk.Entry(
    input_frame,
    font=("Arial", 20, "bold"),
    textvariable=input_text,
    width=32,
    bg="white",
    fg="black",
    bd=2,
    justify=tk.RIGHT
)
input_field.grid(row=0, column=0, padx=1, pady=1)


# Create the buttons frame
btns_frame = tk.Frame(
    main_window,
    width=312,
    height=272,
    bg="grey"
)
btns_frame.pack()


# First row: Clear and Divide
btn_clear_button = tk.Button(
    btns_frame, text="Clear", fg="black",
    width=32, height=3, bd=0, bg="#eee",
    cursor="hand2", command=btn_clear
)
btn_clear_button.grid(
    row=0, column=0, columnspan=3, padx=1, pady=1
)

btn_divide = tk.Button(
    btns_frame, text="/", fg="black",
    width=10, height=3, bd=0, bg="#eee",
    cursor="hand2", command=lambda: btn_click("/")
)
btn_divide.grid(row=0, column=3, padx=1, pady=1)


# Second row: 7, 8, 9, Multiply
btn_7 = tk.Button(
    btns_frame, text="7", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(7)
)
btn_7.grid(row=1, column=0, padx=1, pady=1)

btn_8 = tk.Button(
    btns_frame, text="8", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(8)
)
btn_8.grid(row=1, column=1, padx=1, pady=1)

btn_9 = tk.Button(
    btns_frame, text="9", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(9)
)
btn_9.grid(row=1, column=2, padx=1, pady=1)

btn_multiply = tk.Button(
    btns_frame, text="*", fg="black",
    width=10, height=3, bd=0, bg="#eee",
    cursor="hand2", command=lambda: btn_click("*")
)
btn_multiply.grid(row=1, column=3, padx=1, pady=1)


# Third row: 4, 5, 6, Subtract
btn_4 = tk.Button(
    btns_frame, text="4", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(4)
)
btn_4.grid(row=2, column=0, padx=1, pady=1)

btn_5 = tk.Button(
    btns_frame, text="5", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(5)
)
btn_5.grid(row=2, column=1, padx=1, pady=1)

btn_6 = tk.Button(
    btns_frame, text="6", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(6)
)
btn_6.grid(row=2, column=2, padx=1, pady=1)

btn_subtract = tk.Button(
    btns_frame, text="-", fg="black",
    width=10, height=3, bd=0, bg="#eee",
    cursor="hand2", command=lambda: btn_click("-")
)
btn_subtract.grid(row=2, column=3, padx=1, pady=1)


# Fourth row: 1, 2, 3, Add
btn_1 = tk.Button(
    btns_frame, text="1", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(1)
)
btn_1.grid(row=3, column=0, padx=1, pady=1)

btn_2 = tk.Button(
    btns_frame, text="2", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(2)
)
btn_2.grid(row=3, column=1, padx=1, pady=1)

btn_3 = tk.Button(
    btns_frame, text="3", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(3)
)
btn_3.grid(row=3, column=2, padx=1, pady=1)

btn_add = tk.Button(
    btns_frame, text="+", fg="black",
    width=10, height=3, bd=0, bg="#eee",
    cursor="hand2", command=lambda: btn_click("+")
)
btn_add.grid(row=3, column=3, padx=1, pady=1)


# Fifth row: 0, Decimal, Equals
btn_0 = tk.Button(
    btns_frame, text="0", fg="black",
    width=21, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(0)
)
btn_0.grid(
    row=4, column=0, columnspan=2, padx=1, pady=1
)

btn_decimal = tk.Button(
    btns_frame, text=".", fg="black",
    width=10, height=3, bd=0, bg="#fff",
    cursor="hand2", command=lambda: btn_click(".")
)
btn_decimal.grid(row=4, column=2, padx=1, pady=1)

btn_equals = tk.Button(
    btns_frame, text="=", fg="black",
    width=10, height=3, bd=0, bg="#eee",
    cursor="hand2", command=btn_equal
)
btn_equals.grid(row=4, column=3, padx=1, pady=1)


# Run the calculator
main_window.mainloop()
