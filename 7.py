from tkinter import *
import random
from unittest import result

window = Tk()
window.geometry("500x500")
canvas = Canvas(window, width=450, height=450, relief = SOLID, bd = 1, bg='white')
canvas.pack(anchor='center')
y = 15
count = 0
results = []
def restart():
    global count
    global y
    y = 15
    count = 0
    results.clear()
    canvas.delete('all')
    main()

def main():
    global ball
    ball = canvas.create_oval(125, 125, 350, 350, fill='black')
    canvas.pack(anchor='center')
    window.after(random.randint (5000, 7000), start)

def start():
    global start_time
    import time
    start_time = time.time()
    canvas.itemconfig(ball, fill='green', outline='green')
    canvas.tag_bind(ball, '<Button-1>', click)

def click(event):
    global y
    global count
    y += 20
    count += 1
    import time
    time1 = time.time()
    second = round(time1 - start_time, 3)
    if count < 5:
        main()
        results.append(second)
        score = canvas.create_text(40, y, font=('Arial 14'), text=second)
    else:
        results.append(second)
        total = round(sum(results) / len(results), 3)
        canvas.delete(ball)
        canvas.create_text(225, 225, font=('Arial 14'), text = f'ваше время реакции:{total}')
        window.after(3000,  restart)

main()
window.mainloop()
