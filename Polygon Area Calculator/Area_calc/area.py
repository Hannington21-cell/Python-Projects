class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    @property
    def width(self):
        return self._width 
           
    @width.setter
    def width(self, new_width):
        if not isinstance(new_width, int) or new_width <= 0:
            raise ValueError('Invalid width. Enter a valid positive number.')
        self._width = new_width
    
    @property
    def height(self):
        return self._height
    @height.setter
    def height(self, new_height):
        if not isinstance(new_height, int) or new_height <= 0:
            raise ValueError('Height must be a valid positive number!')
        self._height = new_height 
    
    def get_area(self):
        return self.width * self.height
    def get_perimeter(self):
        return 2 * (self.width + self.height)
    def get_diagonal(self):
        return (self.width**2 + self.height**2)**0.5
    def get_picture(self):
        if self.height > 50 or self.width > 50:
            return 'Too big for picture..'
        picture = ""
        for _ in range(int(self.height)):
            picture += '*' * int(self.width) + '\n'
        return picture
    def get_amount_inside(self, other):
        if not isinstance(other, Rectangle):
            raise ValueError('Argument must be a Rectangle or a square.')
        return int(self.width // other.width) * int(self.height // other.height)
    def __str__(self):
        return f'Rectangle(width={self.width}, height={self.height})'
    
class Square(Rectangle):
    def __init__(self, side_length):
        super().__init__(side_length, side_length)

    @Rectangle.width.setter
    def width(self, side_length):
        if not isinstance(side_length, int) or side_length <= 0:
            raise ValueError('Invalid side length. Enter a valid positive number.')
        self._width = side_length
        self._height = side_length

    @Rectangle.height.setter
    def height(self, side_length):
        if not isinstance(side_length, int) or side_length <= 0:
            raise ValueError('Side length must be a valid positive number!')
        self._width = side_length 
        self._height = side_length

    def set_side(self, side_length):
        if not isinstance(side_length, int) or side_length <= 0:
            raise ValueError('Side length must be a valid positive number!')
        self._width = side_length 
        self._height = side_length 
    def __str__(self):
        return f'Square(side={self.width})'
    
rect = Rectangle(10, 5)
print(rect.get_area())
rect.height = 3
print(rect.get_perimeter())
print(rect)
print(rect.get_picture())

sq = Square(9)
print(sq.get_area())
sq.set_side(4)
print(sq.get_diagonal())
print(sq)
print(sq.get_picture())

rect.height = 8
rect.width = 16
print(rect.get_amount_inside(sq))