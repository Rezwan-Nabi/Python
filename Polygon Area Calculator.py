class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @staticmethod
    def _validate_dimension(value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Dimension must be an integer")
        if value <= 0:
            raise ValueError("Dimension must be positive")

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        self._validate_dimension(value)
        self._width = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        self._validate_dimension(value)
        self._height = value

    @property
    def area(self):
        return self._width * self._height

    @property
    def perimeter(self):
        return 2 * (self._width + self._height)

    @property
    def diagonal(self):
        return (self._width ** 2 + self._height ** 2) ** 0.5

    @property
    def picture(self):
        if self.width > 50 or self.height > 50:
            return "Too big for picture"
        return ("*" * self.width + "\n") * self.height

    def amount_inside(self, shape):
        return (self.width // shape.width) * (self.height // shape.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def __repr__(self):
        return f"Rectangle({self.width}, {self.height})"


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        self._validate_dimension(value)
        self._width = value
        self._height = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        self._validate_dimension(value)
        self._width = value
        self._height = value

    @property
    def side(self):
        return self._width

    @side.setter
    def side(self, value):
        self._validate_dimension(value)
        self._width = value
        self._height = value

    def __str__(self):
        return f"Square(side={self.side})"

    def __repr__(self):
        return f"Square({self.side})"
