class cube:
    def __init__(self, side):
        self.side = side

    def csa_cube(self):
        return 4 * self.side

    def tsa_cube(self):
        return 6 * self.side

    def volume_cube(self):
        return self.side * self.side * self.side


class cone:
    def __init__(self, r, l, h):
        self.r = r
        self.l = l
        self.h = h

    def csa_cone(self):
        return int((22 / 7) * self.r * self.l)
