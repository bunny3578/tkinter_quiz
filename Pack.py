import tkinter as tk

form = tk.Tk()
form.title("Tkinter Pack")
form.geometry("400x300")

form.resizable(True, True)
# 先切左右兩邊
# 左側欄 (Lightgreen, 寬 40)
# side='left' 先佔據左邊，fill='y' 讓它垂直填滿
frame_left = tk.Frame(form, bg="lightgreen", width=40)
frame_left.pack(side="left", fill="y")

# 右側欄 (Lightblue, 寬 40)
# side='right' 佔據右邊，fill='y' 垂直填滿
frame_right = tk.Frame(form, bg="lightblue", width=40)
frame_right.pack(side="right", fill="y")

# 剩下的空間都在中間

# 上層 (Red, 高 60)
# side='top' 佔據中間區域的上方，fill='x' 水平填滿
frame_top = tk.Frame(form, bg="red", height=60)
frame_top.pack(side="top", fill="x")
# 為了不讓Label壓縮 Frame 的高度，propagate 設為 False
frame_top.pack_propagate(False)

# 在紅色frame內加入Labels
label_texts = ["left", "center", "Right"]
for text in label_texts:
    lbl = tk.Label(frame_top, text=text, bg="white", fg="black")
    # expand=True 讓元件平均分佈, anchor='n' 靠上對齊
    lbl.pack(side="left", expand=True, anchor="n")

# 下層 (Blue, 高 30)
# side='bottom' 佔據中間區域的下方
frame_bottom = tk.Frame(form, bg="blue", height=30)
frame_bottom.pack(side="bottom", fill="x")

# 中層 (Yellow, 剩餘空間)
# expand=True 讓它吃掉剩下的所有空間，fill='both' 填滿
frame_middle = tk.Frame(form, bg="yellow")
frame_middle.pack(side="top", expand=True, fill="both")

form.mainloop()
