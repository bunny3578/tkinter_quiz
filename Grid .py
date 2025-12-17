import tkinter as tk

form = tk.Tk()
form.title("Tkinter Grid")
form.geometry("400x300")
form.resizable(True, True)

# Grid 權重設定
# Column: 0(左) 1(中) 2(右)
form.columnconfigure(0, weight=0)  # 左欄固定寬度
form.columnconfigure(1, weight=1)  # 中間欄位隨視窗拉伸
form.columnconfigure(2, weight=0)  # 右欄固定寬度

# Row: 0(上) 1(中) 2(下)
form.rowconfigure(0, weight=0)  # 上層固定高度
form.rowconfigure(1, weight=1)  # 中層隨視窗拉伸
form.rowconfigure(2, weight=0)  # 下層固定高度


# 左側欄 (Row 0-2, Column 0) - Lightgreen
frame_left = tk.Frame(form, bg="lightgreen", width=40)
frame_left.grid(row=0, column=0, rowspan=3, sticky="ns")

# 右側欄 (Row 0-2, Column 2) - Lightblue
frame_right = tk.Frame(form, bg="lightblue", width=40)
frame_right.grid(
    row=0, column=2, rowspan=3, sticky="ns"
)  # 設定 width=40，並使用 sticky='ns' 讓它垂直填滿

# 上層 (Row 0, Column 1) - Red
# 設定 height=60，並使用 sticky='ew' 讓它水平填滿
frame_top = tk.Frame(form, bg="red", height=60)
frame_top.grid(row=0, column=1, sticky="ew")

# 固定高度
frame_top.grid_propagate(False)

# 中層 (Row 1, Column 1) - Yellow
# sticky='nsew' 讓它上下左右都填滿
frame_middle = tk.Frame(form, bg="yellow")
frame_middle.grid(row=1, column=1, sticky="nsew")

# 下層 (Row 2, Column 1) - Blue
# 設定 height=30，，並使用 sticky='ew' 讓它水平填滿
frame_bottom = tk.Frame(form, bg="blue", height=30)
frame_bottom.grid(row=2, column=1, sticky="ew")
# 同樣關閉 propagate，確保高度固定為 30
frame_bottom.grid_propagate(False)

# 設定 frame_top 內部的 Grid 權重，讓三個 Label 平均分佈
frame_top.columnconfigure(0, weight=1)
frame_top.columnconfigure(1, weight=1)
frame_top.columnconfigure(2, weight=1)

# 在紅色frame內加入Labels
label_texts = ["left", "center", "Right"]
for i, text in enumerate(label_texts):
    lbl = tk.Label(frame_top, text=text, bg="white", fg="black")
    # row=0, column=i (0, 1, 2)
    # sticky='n' 確保它靠上對齊
    lbl.grid(row=0, column=i, sticky="n")

form.mainloop()
