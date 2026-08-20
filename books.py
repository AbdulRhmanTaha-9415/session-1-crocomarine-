class Books():
    def __init__(self, name, id, author,fees, puplished_time, is_avalible):
        self.name = name
        self.id = id
        self.author = author
        self.fees = fees
        self.published_time = puplished_time
        self.available = is_avalible

        if self.author:

         self.author.bookspublishedbyhim.append(self)
 

    def show_info(self):
        statues = "Available" if self.available else "Not Available"
        print(f"Book Name: {self.name}, ID: {self.id}, Author: {self.author}, Available: {statues}, Fees: {self.fees}, Published Time: {self.published_time}")


 


        

