class Customer: 
    def __init__(self, name, id): 
        self.name = name 
        self.id = id 
        self.accounts = []

    def __str__(self): 
        return f"Customer(name={self.name}, id={self.id})" 

    def update_id(self, new_id): 
        self.id = new_id
