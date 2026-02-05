class Product:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty

    def add_stock(self, amount):
        self.qty += amount

    def remove_stock(self, amount):
        if amount <= self.qty:
            self.qty -= amount
            return True
        return False

    def total_value(self):
        return self.qty * self.price

    def info(self):
        return f"{self.name} | Narx: {self.price} | Miqdor: {self.qty} | Qiymat: {self.total_value()}"


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, p):
        self.products.append(p)

    def show_products(self):
        for i, p in enumerate(self.products):
            print(i, p.info())

    def stock_in(self, index, qty):
        self.products[index].add_stock(qty)

    def stock_out(self, index, qty):
        if self.products[index].remove_stock(qty):
            print("Chiqarildi")
        else:
            print("Miqdor yetarli emas")

    def total_inventory_value(self):
        return sum(p.total_value() for p in self.products)


inv = Inventory()
inv.add_product(Product("Olma", 5000, 20))
inv.add_product(Product("Banan", 7000, 15))

while True:
    print("\n1.Mahsulot 2.Kirim 3.Chiqim 4.Ro‘yxat 5.Jami qiymat 0.Exit")
    c = input(">>> ")

    if c == "1":
        inv.add_product(Product(input("Nomi: "), int(input("Narx: ")), int(input("Miqdor: "))))
    elif c == "2":
        inv.stock_in(int(input("Index: ")), int(input("Miqdor: ")))
    elif c == "3":
        inv.stock_out(int(input("Index: ")), int(input("Miqdor: ")))
    elif c == "4":
        inv.show_products()
    elif c == "5":
        print("Jami qiymat:", inv.total_inventory_value())
    elif c == "0":
        break
