class BMW:
    def start_engine(self):
        print("BMW engine starts smoothly.")

    def accelerate(self):
        print("BMW accelerates with comfort and control.")


class Ferrari:
    def start_engine(self):
        print("Ferrari engine roars to life!")

    def accelerate(self):
        print("Ferrari accelerates at breathtaking speed!")


# Polymorphism in action
def test_drive(car):
    car.start_engine()
    car.accelerate()


# Creating objects
bmw_car = BMW()
ferrari_car = Ferrari()

# Using polymorphism
print("Testing BMW:")
test_drive(bmw_car)

print("\nTesting Ferrari:")
test_drive(ferrari_car)
