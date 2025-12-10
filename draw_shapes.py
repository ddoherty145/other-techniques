# by Kami Bigdely
# Extract superclass.


class Shape:
    """Base class for all shapes with common visibility functionality."""
    def __init__(self, visible=True):
        self.visible = visible

    def display(self):
        """Display the shape if it's visible."""
        if self.visible:
            print('drew the shape.')

    def set_visible(self, is_visible):
        """Set the visibility of the shape."""
        self.visible = is_visible

    def hide(self):
        """Hide the shape."""
        self.visible = False

    def make_visible(self):
        """Make the shape visible."""
        self.visible = True

    def get_center(self):
        """Get the center point of the shape. Must be implemented by subclasses."""
        raise NotImplementedError("Subclasses must implement get_center()")


class Circle(Shape):
    def __init__(self, x, y, r, visible=True):
        super().__init__(visible)
        self.center_x = x
        self.center_y = y
        self.r = r

    def display(self):
        if self.visible:
            print('drew the circle.')

    def get_center(self):
        return self.center_x, self.center_y


class Rectangle(Shape):
    def __init__(self, x, y, width, height, visible=True):
        super().__init__(visible)
        # left-bottom corner.
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def display(self):
        if self.visible:
            print('drew the rectangle.')

    def get_center(self):
        return self.x + self.width / 2, self.y + self.height / 2


if __name__ == "__main__":
    circle = Circle(0, 0, 10, False)
    circle.set_visible(True)
    circle.display()
    print('center point', circle.get_center())

    rect = Rectangle(10, 10, 20, 5)
    rect.hide()
    rect.display()  # does not display because it's hidden.
    rect.make_visible()
    rect.display()
    print('center point', rect.get_center())