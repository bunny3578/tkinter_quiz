import tkinter as tk

form = tk.Tk()
form.title("Tkinter Place")
form.geometry("400x300")
form.resizable(True, True)

# 左側欄 (relwidth=0.1)
frame_left = tk.Frame(form, bg="lightgreen")
frame_left.place(relx=0, rely=0, relwidth=0.1, relheight=1.0)

# 上層 (Red, relheight=0.2)
# x 位置從 0.1 開始 (左欄之後)
frame_top = tk.Frame(form, bg="red")
frame_top.place(relx=0.1, rely=0, relwidth=0.8, relheight=0.2)
# 在紅色frame內加入Labels
lbl_left = tk.Label(frame_top, text="left", bg="white", fg="black")
lbl_left.place(relx=0.1, rely=0, anchor="n")

lbl_center = tk.Label(frame_top, text="center", bg="white", fg="black")
lbl_center.place(relx=0.5, rely=0, anchor="n")

lbl_right = tk.Label(frame_top, text="Right", bg="white", fg="black")
lbl_right.place(relx=0.9, rely=0, anchor="n")

# 中層 (Yellow, relheight=0.7)
# y 位置從 0.2 開始
frame_middle = tk.Frame(form, bg="yellow")
frame_middle.place(relx=0.1, rely=0.2, relwidth=0.8, relheight=0.7)

# 下層 (Blue, relheight=0.1)
# y 位置從 0.9 開始 (0.2 + 0.7)
frame_bottom = tk.Frame(form, bg="blue")
frame_bottom.place(relx=0.1, rely=0.9, relwidth=0.8, relheight=0.1)

# 右側欄 (relwidth=0.1)
# x 位置從 0.9 開始
frame_right = tk.Frame(form, bg="lightblue")
frame_right.place(relx=0.9, rely=0, relwidth=0.1, relheight=1.0)

form.mainloop()
