import tkinter as tk
from tkinter import messagebox

from editor import Editor
from shapes import EllipseShape, LineShape, PointShape, RectShape
from toolbar import Toolbar

SHAPE_CLASSES = [
    PointShape,
    LineShape,
    RectShape,
    EllipseShape,
]


class App:
    TITLE = "Lab3 - Графічний редактор"

    def __init__(self, root):
        self.root = root
        self.type_var = tk.StringVar(value=PointShape.key)
        self.create_menu()
        self.create_toolbar()
        self.create_canvas()
        self.editor = Editor(self.canvas)
        self.bind_events()
        self.select(PointShape)

    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Новий", command=self.on_file_new)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.root.destroy)
        menubar.add_cascade(label="Файл", menu=file_menu)

        objects_menu = tk.Menu(menubar, tearoff=0)
        for cls in SHAPE_CLASSES:
            objects_menu.add_command(
                label=cls.name,
                command=lambda c=cls: self.select(c),
            )
        menubar.add_cascade(label="Об'єкти", menu=objects_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Про програму", command=self.on_about)
        menubar.add_cascade(label="Довідка", menu=help_menu)

        self.root.config(menu=menubar)

    def create_toolbar(self):
        self.toolbar = Toolbar(self.root)
        self.toolbar.pack(side="top", fill="x")
        tk.Frame(self.root, height=1, bg="#c9d0dc").pack(side="top", fill="x")
        for cls in SHAPE_CLASSES:
            self.toolbar.add_button(
                cls.key,
                cls.tip,
                lambda c=cls: self.select(c),
            )

    def create_canvas(self):
        self.canvas = tk.Canvas(self.root, background="white", cursor="crosshair")
        self.canvas.pack(side="top", fill="both", expand=True)

    def bind_events(self):
        self.canvas.bind("<ButtonPress-1>", self.editor.on_lb_down)
        self.canvas.bind("<B1-Motion>", self.editor.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self.editor.on_lb_up)

    def select(self, shape_cls):
        self.editor.set_shape_type(shape_cls)
        self.type_var.set(shape_cls.key)
        self.toolbar.set_pressed(shape_cls.key)
        self.root.title(f"{self.TITLE} - {shape_cls.name}")

    def on_file_new(self):
        self.editor.clear()

    def on_about(self):
        messagebox.showinfo(
            "Довідка",
            "Лабораторна робота №3\nГрафічний редактор",
        )


def main():
    root = tk.Tk()
    root.geometry("860x560")
    root.minsize(500, 320)
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
