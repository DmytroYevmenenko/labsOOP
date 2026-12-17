from shapes import PointShape

MAX_SHAPES = 115


class ShapeArray:
    def __init__(self, limit=MAX_SHAPES):
        self.limit = limit
        self.items = []

    def add(self, shape):
        if len(self.items) >= self.limit:
            return False
        self.items.append(shape)
        return True

    def clear(self):
        self.items.clear()

    def draw_all(self, canvas):
        canvas.delete("shape")
        for shape in self.items:
            shape.draw(canvas, rubber=False)


class Editor:
    def __init__(self, canvas):
        self.canvas = canvas
        self.storage = ShapeArray(MAX_SHAPES)
        self.shape_cls = PointShape
        self.current = None

    def set_shape_type(self, shape_cls):
        self.shape_cls = shape_cls

    def on_lb_down(self, event):
        if len(self.storage.items) >= self.storage.limit:
            self.current = None
            return
        self.current = self.shape_cls()
        self.current.set_start(event.x, event.y)

    def on_mouse_move(self, event):
        if self.current is None:
            return
        self.current.set_end(event.x, event.y)
        self.canvas.delete("rubber")
        self.current.draw(self.canvas, rubber=True)

    def on_lb_up(self, event):
        if self.current is None:
            return
        self.current.set_end(event.x, event.y)
        self.canvas.delete("rubber")
        self.storage.add(self.current)
        self.current.draw(self.canvas, rubber=False)
        self.current = None

    def paint(self):
        self.storage.draw_all(self.canvas)

    def clear(self):
        self.storage.clear()
        self.current = None
        self.canvas.delete("all")
