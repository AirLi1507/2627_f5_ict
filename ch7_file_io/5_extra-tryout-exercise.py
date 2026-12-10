# define item class


class Item:
    def __init__(self, name, description, price):
        self.name: str = name
        self.description: str = description
        self.price: int = price

    def __str__(self):
        return f"---<< {self.name} >>---\n\nDescription: {self.description}\n\nPrice: {self.price}\n\n{"-"*12+"-"*len(self.name)}\n"


# initialize inventory list
inventory: list[Item] = []

# define function that loads inventory content into variable `inventory`


def load_inventory():
    global inventory
    with open("inventory.txt", "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                name, description, price = line.split("|")
                inventory.append(Item(name, description, int(price)))


# define function that displays content in inventory
def display_inventory():
    for i in inventory:
        print(i)

# load inventory on start


load_inventory()

if len(inventory) == 0:
    print("There is no item in the inventory yet. Add some?")
    while True:
        name = input("Item Name: ")
        description = input("Item Description: ")
        price = int(input("Item Price: "))
        with open("inventory.txt", "a", encoding="utf-8") as file:
            file.write(f"{name}|{description}|{price}\n")
        load_inventory()
        display_inventory()
else:
    display_inventory()
    while True:
        name = input("Item Name: ")
        description = input("Item Description: ")
        price = int(input("Item Price: "))
        with open("inventory.txt", "a", encoding="utf-8") as file:
            file.write(f"{name}|{description}|{price}\n")
        load_inventory()
        display_inventory()
