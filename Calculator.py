import tkinter as tk
import math
import random


# =========================================================
# MAIN WINDOW
# =========================================================

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("900x950")
root.minsize(700, 750)
root.configure(bg="#080b1a")


# =========================================================
# COLORS
# =========================================================

BG = "#111528"
PANEL = "#0a0c20"
DISPLAY_BG = "#101a35"

NUMBER_BG = "#1b3b9a"
NUMBER_HOVER = "#0a2c8a"

FUNCTION_BG = "#102b47"
FUNCTION_HOVER = "#16486d"

OPERATOR_BG = "#3122B6"
OPERATOR_HOVER = "#3d2ca0"

MEMORY_BG = "#8b168f"
MEMORY_HOVER = "#b51cae"

CLEAR_BG = "#c21b83"
CLEAR_HOVER = "#ed269e"

EQUAL_BG = "#a928e8"
EQUAL_HOVER = "#d54cff"

TEXT = "#f5f7ff"
SECONDARY = "#9da8c7"


# =========================================================
# VARIABLES
# =========================================================

memory = 0
degree_mode = True
first_mode = False


# =========================================================
# DISPLAY
# =========================================================

display_var = tk.StringVar(value="0")
expression_var = tk.StringVar(value="")

display_frame = tk.Frame(
    root,
    bg=DISPLAY_BG,
    highlightbackground="#20cfff",
    highlightthickness=2
)

display_frame.pack(
    padx=25,
    pady=(25, 8),
    fill="x"
)


expression_label = tk.Label(
    display_frame,
    textvariable=expression_var,
    bg=DISPLAY_BG,
    fg=SECONDARY,
    font=("Segoe UI", 15),
    anchor="e"
)

expression_label.pack(
    fill="x",
    padx=20,
    pady=(12, 0)
)


display = tk.Label(
    display_frame,
    textvariable=display_var,
    bg=DISPLAY_BG,
    fg=TEXT,
    font=("Segoe UI", 38, "bold"),
    anchor="e"
)

display.pack(
    fill="x",
    padx=20,
    pady=(0, 15)
)


# =========================================================
# HEADER
# =========================================================

header = tk.Frame(
    root,
    bg=BG
)

header.pack(
    fill="x",
    padx=30,
    pady=8
)


title = tk.Label(
    header,
    text="✦  SCIENTIFIC CALCULATOR",
    bg=BG,
    fg="#9f8cff",
    font=("Segoe UI", 18, "bold")
)

title.pack(side="left")


mode_label = tk.Label(
    header,
    text="DEG",
    bg=BG,
    fg="#b8c3e5",
    font=("Segoe UI", 13, "bold")
)

mode_label.pack(side="right")


# =========================================================
# FUNCTIONS
# =========================================================

def update_display(value):
    display_var.set(str(value))


def get_value():
    try:
        return float(display_var.get())
    except:
        return 0


def append(value):

    current = display_var.get()

    if current == "0" or current == "Error":
        display_var.set(str(value))
    else:
        display_var.set(current + str(value))


def clear():
    display_var.set("0")
    expression_var.set("")


def backspace():

    value = display_var.get()

    if len(value) <= 1:
        display_var.set("0")
    else:
        display_var.set(value[:-1])


def calculate():

    try:

        expression = display_var.get()

        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")
        expression = expression.replace("^", "**")

        result = eval(expression, {
            "__builtins__": None
        }, {})

        expression_var.set(display_var.get() + " =")

        if isinstance(result, float):
            if result.is_integer():
                result = int(result)

        display_var.set(str(result))

    except:
        display_var.set("Error")


# =========================================================
# BASIC OPERATIONS
# =========================================================

def square():

    try:
        result = get_value() ** 2
        display_var.set(format_result(result))
    except:
        display_var.set("Error")


def cube():

    try:
        result = get_value() ** 3
        display_var.set(format_result(result))
    except:
        display_var.set("Error")


def reciprocal():

    try:

        value = get_value()

        if value == 0:
            raise ValueError

        result = 1 / value

        display_var.set(format_result(result))

    except:
        display_var.set("Error")


def factorial():

    try:

        value = get_value()

        if value < 0 or value != int(value):
            raise ValueError

        result = math.factorial(int(value))

        display_var.set(format_result(result))

    except:
        display_var.set("Error")


def square_root():

    try:

        value = get_value()

        if value < 0:
            raise ValueError

        result = math.sqrt(value)

        display_var.set(format_result(result))

    except:
        display_var.set("Error")


def cube_root():

    try:

        value = get_value()

        result = value ** (1 / 3)

        display_var.set(format_result(result))

    except:
        display_var.set("Error")


def percentage():

    try:

        value = get_value()

        result = value / 100

        display_var.set(format_result(result))

    except:
        display_var.set("Error")


def negate():

    try:

        value = get_value()

        display_var.set(format_result(-value))

    except:
        display_var.set("Error")


# =========================================================
# SCIENTIFIC FUNCTIONS
# =========================================================

def angle_value(value):

    if degree_mode:
        return math.radians(value)

    return value


def trig_sin():

    try:
        result = math.sin(angle_value(get_value()))
        display_var.set(format_result(result))
    except:
        display_var.set("Error")


def trig_cos():

    try:
        result = math.cos(angle_value(get_value()))
        display_var.set(format_result(result))
    except:
        display_var.set("Error")


def trig_tan():

    try:
        result = math.tan(angle_value(get_value()))
        display_var.set(format_result(result))
    except:
        display_var.set("Error")


def hyper_sin():

    try:
        result = math.sinh(get_value())
        display_var.set(format_result(result))
    except:
        display_var.set("Error")


def hyper_cos():

    try:
        result = math.cosh(get_value())
        display_var.set(format_result(result))
    except:
        display_var.set("Error")


def hyper_tan():

    try:
        result = math.tanh(get_value())
        display_var.set(format_result(result))
    except:
        display_var.set("Error")


def logarithm():

    try:

        value = get_value()

        if value <= 0:
            raise ValueError

        result = math.log10(value)

        display_var.set(format_result(result))

    except:
        display_var.set("Error")


def natural_log():

    try:

        value = get_value()

        if value <= 0:
            raise ValueError

        result = math.log(value)

        display_var.set(format_result(result))

    except:
        display_var.set("Error")


def exponential():

    try:

        result = math.exp(get_value())

        display_var.set(format_result(result))

    except:
        display_var.set("Error")


def pi_value():
    display_var.set(format_result(math.pi))


def random_value():
    display_var.set(format_result(random.random()))


def euler_number():
    display_var.set(format_result(math.e))


# =========================================================
# POWER
# =========================================================

def power():

    try:

        value = get_value()

        display_var.set(str(value) + "**")

    except:
        display_var.set("Error")


# =========================================================
# DEG / RAD
# =========================================================

def toggle_degree():

    global degree_mode

    degree_mode = not degree_mode

    if degree_mode:
        mode_label.config(text="DEG")
    else:
        mode_label.config(text="RAD")


# =========================================================
# MEMORY
# =========================================================

def memory_clear():
    global memory
    memory = 0


def memory_add():

    global memory

    try:
        memory += get_value()
    except:
        pass


def memory_subtract():

    global memory

    try:
        memory -= get_value()
    except:
        pass


def memory_recall():
    display_var.set(format_result(memory))


# =========================================================
# FORMAT RESULT
# =========================================================

def format_result(value):

    if isinstance(value, float):

        if value == 0:
            return "0"

        if value.is_integer():
            return str(int(value))

        return f"{value:.12g}"

    return str(value)


# =========================================================
# BUTTON FUNCTION
# =========================================================

def make_button(
    parent,
    text,
    command,
    row,
    column,
    bg,
    hover,
    colspan=1,
    rowspan=1
):

    button = tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=TEXT,
        activebackground=hover,
        activeforeground="white",
        font=("Segoe UI", 15, "bold"),
        bd=0,
        relief="flat",
        cursor="hand2"
    )

    button.grid(
        row=row,
        column=column,
        columnspan=colspan,
        rowspan=rowspan,
        sticky="nsew",
        padx=5,
        pady=5
    )

    def on_enter(event):
        button.configure(bg=hover)

    def on_leave(event):
        button.configure(bg=bg)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)

    return button


# =========================================================
# BUTTON AREA
# =========================================================

button_frame = tk.Frame(
    root,
    bg=PANEL
)

button_frame.pack(
    padx=25,
    pady=10,
    fill="both",
    expand=True
)


# 8 columns
for i in range(8):
    button_frame.columnconfigure(i, weight=1)

# 6 rows
for i in range(6):
    button_frame.rowconfigure(i, weight=1)


# =========================================================
# ROW 1
# =========================================================

make_button(
    button_frame, "Deg",
    toggle_degree,
    0, 0,
    OPERATOR_BG, OPERATOR_HOVER
)

make_button(
    button_frame, "(",
    lambda: append("("),
    0, 1,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, ")",
    lambda: append(")"),
    0, 2,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "%",
    percentage,
    0, 3,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "MC",
    memory_clear,
    0, 4,
    MEMORY_BG, MEMORY_HOVER
)

make_button(
    button_frame, "M+",
    memory_add,
    0, 5,
    MEMORY_BG, MEMORY_HOVER
)

make_button(
    button_frame, "M-",
    memory_subtract,
    0, 6,
    MEMORY_BG, MEMORY_HOVER
)

make_button(
    button_frame, "MR",
    memory_recall,
    0, 7,
    MEMORY_BG, MEMORY_HOVER
)


# =========================================================
# ROW 2
# =========================================================

make_button(
    button_frame, "1/x",
    reciprocal,
    1, 0,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "x²",
    square,
    1, 1,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "x³",
    cube,
    1, 2,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "yˣ",
    power,
    1, 3,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "C",
    clear,
    1, 4,
    CLEAR_BG, CLEAR_HOVER
)

make_button(
    button_frame, "+/−",
    negate,
    1, 5,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "÷",
    lambda: append("÷"),
    1, 6,
    OPERATOR_BG, OPERATOR_HOVER
)

make_button(
    button_frame, "×",
    lambda: append("×"),
    1, 7,
    OPERATOR_BG, OPERATOR_HOVER
)


# =========================================================
# ROW 3
# =========================================================

make_button(
    button_frame, "x!",
    factorial,
    2, 0,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "√",
    square_root,
    2, 1,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "³√",
    cube_root,
    2, 2,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "log",
    logarithm,
    2, 3,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "7",
    lambda: append("7"),
    2, 4,
    NUMBER_BG, NUMBER_HOVER
)

make_button(
    button_frame, "8",
    lambda: append("8"),
    2, 5,
    NUMBER_BG, NUMBER_HOVER
)

make_button(
    button_frame, "9",
    lambda: append("9"),
    2, 6,
    NUMBER_BG, NUMBER_HOVER
)

make_button(
    button_frame, "−",
    lambda: append("-"),
    2, 7,
    OPERATOR_BG, OPERATOR_HOVER
)


# =========================================================
# ROW 4
# =========================================================

make_button(
    button_frame, "sin",
    trig_sin,
    3, 0,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "cos",
    trig_cos,
    3, 1,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "tan",
    trig_tan,
    3, 2,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "ln",
    natural_log,
    3, 3,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "4",
    lambda: append("4"),
    3, 4,
    NUMBER_BG, NUMBER_HOVER
)

make_button(
    button_frame, "5",
    lambda: append("5"),
    3, 5,
    NUMBER_BG, NUMBER_HOVER
)

make_button(
    button_frame, "6",
    lambda: append("6"),
    3, 6,
    NUMBER_BG, NUMBER_HOVER
)

make_button(
    button_frame, "+",
    lambda: append("+"),
    3, 7,
    OPERATOR_BG, OPERATOR_HOVER
)


# =========================================================
# ROW 5
# =========================================================

make_button(
    button_frame, "sinh",
    hyper_sin,
    4, 0,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "cosh",
    hyper_cos,
    4, 1,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "tanh",
    hyper_tan,
    4, 2,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "eˣ",
    exponential,
    4, 3,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "1",
    lambda: append("1"),
    4, 4,
    NUMBER_BG, NUMBER_HOVER
)

make_button(
    button_frame, "2",
    lambda: append("2"),
    4, 5,
    NUMBER_BG, NUMBER_HOVER
)

make_button(
    button_frame, "3",
    lambda: append("3"),
    4, 6,
    NUMBER_BG, NUMBER_HOVER
)

# Equal button starts here and spans 2 rows
make_button(
    button_frame, "=",
    calculate,
    4, 7,
    EQUAL_BG, EQUAL_HOVER,
    rowspan=2
)


# =========================================================
# ROW 6
# =========================================================

make_button(
    button_frame, "1st",
    lambda: None,
    5, 0,
    OPERATOR_BG, OPERATOR_HOVER
)

make_button(
    button_frame, "π",
    pi_value,
    5, 1,
    OPERATOR_BG, OPERATOR_HOVER
)

make_button(
    button_frame, "EE",
    euler_number,
    5, 2,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "rnd",
    random_value,
    5, 3,
    FUNCTION_BG, FUNCTION_HOVER
)

make_button(
    button_frame, "0",
    lambda: append("0"),
    5, 4,
    NUMBER_BG, NUMBER_HOVER,
    colspan=2
)

make_button(
    button_frame, ".",
    lambda: append("."),
    5, 6,
    NUMBER_BG, NUMBER_HOVER
)


# =========================================================
# KEYBOARD SUPPORT
# =========================================================

def keyboard(event):

    key = event.keysym
    char = event.char

    if char in "0123456789.+-*/()":
        append(char)

    elif char == "%":
        percentage()

    elif key in ("Return", "KP_Enter"):
        calculate()

    elif key == "BackSpace":
        backspace()

    elif key == "Escape":
        clear()


root.bind("<Key>", keyboard)


# =========================================================
# START
# =========================================================

root.mainloop()