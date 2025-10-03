import tkinter as tk
from tkinter import messagebox

class RoundedButton(tk.Canvas):
    def __init__(self, parent, width, height, cornerradius, padding, bg_color, fg_color, text, font, command=None):
        super().__init__(parent, width=width, height=height,
                         highlightthickness=0, bg=parent['bg'])
        self.command = command
        self.bg_color = bg_color
        self.fg_color = fg_color
        self.cornerradius = cornerradius
        self.padding = padding
        self.text = text
        self.font = font
        self.width = width
        self.height = height
        self.draw_button()
        self.bind("<ButtonRelease-1>", self._on_click)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)

    def draw_button(self):
        self.delete("all")
        r = self.cornerradius
        h = self.height
        w = self.width

        # draw rounded rectangle:
        self.create_arc((self.padding, self.padding, 2*r + self.padding, 2*r + self.padding), start=90, extent=90, fill=self.bg_color, outline=self.bg_color)
        self.create_arc((w - 2*r - self.padding, self.padding, w - self.padding, 2*r + self.padding), start=0, extent=90, fill=self.bg_color, outline=self.bg_color)
        self.create_arc((self.padding, h - 2*r - self.padding, 2*r + self.padding, h - self.padding), start=180, extent=90, fill=self.bg_color, outline=self.bg_color)
        self.create_arc((w - 2*r - self.padding, h - 2*r - self.padding, w - self.padding, h - self.padding), start=270, extent=90, fill=self.bg_color, outline=self.bg_color)

        self.create_rectangle((r + self.padding, self.padding, w - r - self.padding, h - self.padding), fill=self.bg_color, outline=self.bg_color)
        self.create_rectangle((self.padding, r + self.padding, w - self.padding, h - r - self.padding), fill=self.bg_color, outline=self.bg_color)

        # draw text
        self.create_text(w//2, h//2, text=self.text, fill=self.fg_color, font=self.font)

    def _on_click(self, event):
        if self.command:
            self.command()

    def _on_enter(self, event):
        self.bg_color_old = self.bg_color
        self.bg_color = self._lighten_color(self.bg_color, 0.9)
        self.draw_button()

    def _on_leave(self, event):
        self.bg_color = self.bg_color_old
        self.draw_button()

    def _lighten_color(self, color, factor=0.7):
        color = color.lstrip('#')
        rgb = [int(color[i:i+2], 16) for i in (0, 2, 4)]
        rgb = [int(min(255, c + (255 - c) * factor)) for c in rgb]
        return "#%02x%02x%02x" % tuple(rgb)

def on_focus_in(event):
    event.widget.config(highlightbackground="#007AFF", highlightcolor="#007AFF", highlightthickness=3)

def on_focus_out(event):
    event.widget.config(highlightbackground="#CCCCCC", highlightcolor="#CCCCCC", highlightthickness=1)

def check_triangle():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        c = int(entry_c.get())
    except ValueError:
        messagebox.showerror("Ошибка", "Введите целые числа")
        return

    if a <= 0 or b <= 0 or c <= 0:
        messagebox.showinfo("Результат", "Стороны должны быть положительными")
        return

    if a + b <= c or a + c <= b or b + c <= a:
        messagebox.showinfo("Результат", "Треугольник не существует")
    elif a == b == c:
        messagebox.showinfo("Результат", "Треугольник равносторонний")
    elif a == b or b == c or a == c:
        messagebox.showinfo("Результат", "Треугольник равнобедренный")
    else:
        messagebox.showinfo("Результат", "Треугольник разносторонний")

root = tk.Tk()
root.title("Проверка треугольника")
root.attributes('-fullscreen', True)
root.configure(bg="#F9F9F9")

frame = tk.Frame(root, bg="#F9F9F9")
frame.place(relx=0.5, rely=0.5, anchor='center')

title = tk.Label(frame, text="Проверка треугольника", font=("SF Pro Text", 36), fg="#1D1D1F", bg="#F9F9F9")
title.grid(row=0, column=0, columnspan=2, pady=(0, 30))

labels = ["Сторона a:", "Сторона b:", "Сторона c:"]
entries = []
for i, text in enumerate(labels):
    lbl = tk.Label(frame, text=text, font=("SF Pro Text", 20), fg="#3C3C43", bg="#F9F9F9")
    lbl.grid(row=i + 1, column=0, sticky="e", padx=8, pady=12)
    entry = tk.Entry(frame, font=("SF Pro Text", 20), width=8, bd=0, relief="flat", fg="#1D1D1F", justify="center", bg="#FFFFFF",
                     highlightbackground="#CCCCCC", highlightcolor="#CCCCCC", highlightthickness=1, insertbackground="#1D1D1F")
    entry.grid(row=i + 1, column=1, padx=10, pady=12)
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    entries.append(entry)

entry_a, entry_b, entry_c = entries

btn = RoundedButton(frame, width=220, height=60, cornerradius=30, padding=5,
                    bg_color="#007AFF", fg_color="#FFFFFF", text="Проверить",
                    font=("SF Pro Text Semibold", 22), command=check_triangle)
btn.grid(row=4, column=0, columnspan=2, pady=(30, 10))

def exit_fullscreen(event):
    root.destroy()

root.bind('<Escape>', exit_fullscreen)

root.mainloop()
