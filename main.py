import tkinter as tk
from tkinter import ttk
import random
import matplotlib.pyplot as plt

# -------------------------------
# GLOBAL VARIABLES
# -------------------------------
arr = []

# -------------------------------
# GENERATE RANDOM ARRAY
# -------------------------------
def generate_array():
    global arr
    arr = [random.randint(10, 100) for _ in range(25)]
    draw_array(arr, ["blue" for _ in range(len(arr))])

# -------------------------------
# DRAW ARRAY USING MATPLOTLIB
# -------------------------------
def draw_array(arr, color_array):
    plt.clf()
    plt.bar(range(len(arr)), arr, color=color_array)
    plt.title("Sorting Algorithm Visualizer")
    plt.pause(0.1)

# -------------------------------
# BUBBLE SORT
# -------------------------------
def bubble_sort():
    global arr
    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):

            color = ["blue"] * len(arr)
            color[j] = "red"
            color[j + 1] = "red"

            draw_array(arr, color)

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                color[j] = "green"
                color[j + 1] = "green"
                draw_array(arr, color)

    draw_array(arr, ["green"] * len(arr))

# -------------------------------
# SELECTION SORT
# -------------------------------
def selection_sort():
    global arr
    n = len(arr)

    for i in range(n):
        min_idx = i

        for j in range(i + 1, n):
            color = ["blue"] * len(arr)
            color[min_idx] = "red"
            color[j] = "yellow"

            draw_array(arr, color)

            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        draw_array(arr, ["green" if x <= i else "blue" for x in range(len(arr))])

    draw_array(arr, ["green"] * len(arr))
# -------------------------------
# INSERTION SORT
# -------------------------------
    def insertion_sort():
        global arr
        n = len(arr)

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]

            color = ["blue"] * len(arr)
            color[j] = "red"
            color[j + 1] = "red"

            draw_array(arr, color)
            j -= 1

        arr[j + 1] = key
        draw_array(arr, ["green" if x <= i else "blue" for x in range(len(arr))])

    draw_array(arr, ["green"] * len(arr))

# -------------------------------
# START SORTING
# -------------------------------
def start_sort():
    algo = algo_menu.get()

    if algo == "Bubble Sort":
        bubble_sort()
    elif algo == "Selection Sort":
        selection_sort()
    elif algo == "Insertion Sort":
        insertion_sort()
# -------------------------------
# TKINTER UI
# -------------------------------
window = tk.Tk()
window.title("Sorting Algorithm Visualizer")
window.geometry("400x200")

# Dropdown Menu
algo_menu = ttk.Combobox(window, values=["Bubble Sort", "Selection Sort","Insertion Sort"])
algo_menu.current(0)
algo_menu.pack(pady=10)

# Buttons
btn_generate = tk.Button(window, text="Generate Array", command=generate_array)
btn_generate.pack(pady=5)

btn_start = tk.Button(window, text="Start Sorting", command=start_sort)
btn_start.pack(pady=5)

# Matplotlib Interactive Mode
plt.ion()

# Run window
window.mainloop()

