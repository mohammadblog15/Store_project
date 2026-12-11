class Cusstomer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def display_info(self):
        print(f'Name: {self.name} and Phone: {self.phone}')

    def update_customer(self, new_phone):
        
            self.phone = new_phone