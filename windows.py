import tkinter as tk

window = tk.Tk()
window.title("Geometry Managers Demo")
window.geometry("400x300")

# --- 使用 pack() ---
frame_pack = tk.Frame(window, bg="lightblue")
frame_pack.pack(side="left", fill="both", expand=True)

tk.Label(frame_pack, text="Label A", bg="red").pack(side="top")
tk.Label(frame_pack, text="Label B", bg="green").pack(side="left")
tk.Label(frame_pack, text="Label C", bg="yellow").pack(side="bottom")

# --- 使用 grid() ---
frame_grid = tk.Frame(window, bg="lightgreen")
frame_grid.pack(side="left", fill="both", expand=True)

tk.Label(frame_grid, text="Label 1", bg="pink").grid(row=0, column=0)
tk.Label(frame_grid, text="Label 2", bg="orange").grid(row=0, column=1)
tk.Label(frame_grid, text="Label 3", bg="purple").grid(row=1, column=0, columnspan=2)

# --- 使用 place() ---
frame_place = tk.Frame(window, bg="lightyellow")
frame_place.pack(side="left", fill="both", expand=True)

tk.Label(frame_place, text="X", bg="cyan").place(x=20, y=20)
tk.Label(frame_place, text="Y", bg="magenta").place(relx=0.5, rely=0.5)
tk.Label(frame_place, text="Z", bg="gray").place(x=100, y=150)

window.mainloop()
