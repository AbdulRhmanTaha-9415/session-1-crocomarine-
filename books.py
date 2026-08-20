class Books():
    def __init__(self, name, id, author):
        self.name = name
        self.id = id
        self.author = author
        self.available = True

    def show_info(self):
        statues = "Available" if self.available else "Not Available"
        print(f"Book Name: {self.name}, ID: {self.id}, Author: {self.author}, Available: {statues}")
        

