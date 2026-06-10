class Phone:
    def __init__(self,model,battery):
        self.model=model
        self.battery=battery
    def use_phone(self):
        self.battery -= 5
        print(f"Battery:{my_phone.battery}%")

my_phone=Phone("Iphone",80)
print(my_phone.use_phone())
print(my_phone.use_phone())

