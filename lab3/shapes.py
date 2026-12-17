from abc import ABC, abstractmethod


class Shape(ABC):
    key = ""
    name = ""
    tip = ""
    rubber_color = "black"
    rubber_dash = (4, 4)

    def __init__(self):
        self.x1 = 0
        self.y1 = 0
        self.x2 = 0
        self.y2 = 0

    def set_start(self, x, y):
        self.x1 = x
        self.y1 = y
        self.x2 = x
        self.y2 = y

    def set_end(self, x, y):
        self.x2 = x
        self.y2 = y

    @staticmethod
    def tag(rubber):
        return "rubber" if rubber else "shape"

    @abstractmethod
    def draw(self, canvas, rubber=False):
        pass


class PointShape(Shape):
    key = "point"
    name = "Крапка"
    tip = "Крапка"

    def draw(self, canvas, rubber=False):
        if rubber:
            return
        r = 2
        canvas.create_oval(
            self.x1 - r,
            self.y1 - r,
            self.x1 + r,
            self.y1 + r,
            fill="black",
            outline="black",
            tags=self.tag(rubber),
        )


class LineShape(Shape):
    key = "line"
    name = "Лінія"
    tip = "Лінія"

    def draw(self, canvas, rubber=False):
        if rubber:
            canvas.create_line(
                self.x1,
                self.y1,
                self.x2,
                self.y2,
                fill=self.rubber_color,
                dash=self.rubber_dash,
                tags=self.tag(True),
            )
        else:
            canvas.create_line(
                self.x1,
                self.y1,
                self.x2,
                self.y2,
                fill="black",
                tags=self.tag(False),
            )


class BoxShape(Shape):
    from_center = False
    fill = None

    def box(self):
        if self.from_center:
            return (
                2 * self.x1 - self.x2,
                2 * self.y1 - self.y2,
                self.x2,
                self.y2,
            )
        return self.x1, self.y1, self.x2, self.y2

    def style(self, rubber):
        if rubber:
            return {
                "outline": self.rubber_color,
                "dash": self.rubber_dash,
                "fill": "",
            }
        return {
            "outline": "black",
            "fill": "" if self.fill is None else self.fill,
        }


class RectShape(BoxShape):
    key = "rect"
    name = "Прямокутник"
    tip = "Прямокутник"
    from_center = True
    fill = "white"

    def draw(self, canvas, rubber=False):
        x1, y1, x2, y2 = self.box()
        canvas.create_rectangle(
            x1,
            y1,
            x2,
            y2,
            tags=self.tag(rubber),
            **self.style(rubber),
        )


class EllipseShape(BoxShape):
    key = "ellipse"
    name = "Еліпс"
    tip = "Еліпс"
    from_center = False
    fill = None

    def draw(self, canvas, rubber=False):
        x1, y1, x2, y2 = self.box()
        canvas.create_oval(
            x1,
            y1,
            x2,
            y2,
            tags=self.tag(rubber),
            **self.style(rubber),
        )
