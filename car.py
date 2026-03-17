class car:
    def __init__(self,brand,color,seat_fabric):
        self.brand=brand
        self.color=color
        self.seat_fabric=seat_fabric
    def __str__(self):
        return f"The car's brand is {self.brand} with a shade of {self.color} with a {self.seat_fabric}"
car1=car("BMW","black","leather")
print(car1)

        