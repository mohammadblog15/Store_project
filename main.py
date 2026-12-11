class Cusstomer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Phone: {self.phone}")

customers = [
    Cusstomer("Sara", "09120000001"),
    Cusstomer("Amir", "09120000002"),
    Cusstomer("Neda", "09120000003"),
]
for customer in customers:
    customer.display_info()
print("-" * 20)