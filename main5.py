class Robot:
    def __init__(self, name, model):
        self.name = name
        self.model = model

    def introduce(self):
        print("Hello! My name is", self.name, "and my model is", self.model)

print("Enter details for Robot 1:")
name1 = input("Enter robot name: ")
model1 = input("Enter robot model: ")

robot1 = Robot(name1, model1)

print("Enter details for Robot 2:")
name2 = input("Enter robot name: ")
model2 = input("Enter robot model: ")

robot2 = Robot(name2, model2)

print("Robot Introductions:")
robot1.introduce()
robot2.introduce()