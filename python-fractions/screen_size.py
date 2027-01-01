import tkinter as tk

from aspect_ratio import aspect_ratio

if __name__ == "__main__":
    window = tk.Tk()
    width = window.winfo_screenwidth()
    height = window.winfo_screenheight()
    window.destroy()
    print(f"{width}x{height} → {aspect_ratio(width, height)}")
