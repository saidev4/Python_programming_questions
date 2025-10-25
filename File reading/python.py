class Owner:
    def __init__(self,name,contact):
        self.name = name 
        self.contact = contact 
    
    def get_owner_details(self):
        return f'{self.name}, {self.contact}'

if __name__ == "__main__":
    owner = Owner("Saladula Saikumar", "saladula@example.com")
    print(owner.get_owner_details())




