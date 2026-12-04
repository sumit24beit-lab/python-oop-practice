class Product:
    def __init__(self, product_id, product_name, unit_price, quantity):
        self.product_id=product_id
        self.product_name=product_name
        self.unit_price=unit_price
        self.quantity=quantity
    def calculate_total_price(self):
        return self.unit_price * self.quantity
    def display_product_details(self):
        print(f"Product ID: {self.product_id}")
        print(f"Product Name: {self.product_name}")
        print(f"Unit Price: ₹{self.unit_price}")
        print(f"Quantity: {self.quantity}")
        print(f"Total Price: ₹{self.calculate_total_price()}")
class ShoppingCart:
    def __init__(self, order_id, customer_name, products):
        self.order_id=order_id
        self.customer_name=customer_name
        self.products=products
    def calculate_subtotal(self):
        subtotal = 0
        for product in self.products:
            subtotal += product.calculate_total_price()
        return subtotal
    def calculate_discount(self):
        if self.calculate_subtotal() >= 1500:
            return self.calculate_subtotal() * (5/100)
        else:
            return 0
    def calculate_tax(self):
        return (self.calculate_subtotal() - self.calculate_discount()) * (5/100)
    def calculate_delivery_charge(self):
        return 50
    def calculate_final_amount(self):
        return self.calculate_subtotal() + self.calculate_tax() + self.calculate_delivery_charge() - self.calculate_discount()
    def display_order_summary(self):
        print(f"Order ID: {self.order_id}")
        print(f"Customer Name: {self.customer_name}")
        print("\n--------------- ORDER DETAILS ---------------\n")
        for index, product_detail in enumerate(self.products):
            product_detail.display_product_details()
            if index < len(self.products) - 1:
                print("\n---------------------------------------------\n")
        print("\n--------------- BILL SUMMARY ----------------\n")
        print(f"Subtotal: ₹{self.calculate_subtotal()}")
        print(f"Discount (5%): ₹{self.calculate_discount()}")
        print(f"Taxable Amount: ₹{self.calculate_subtotal() - self.calculate_discount()}")
        print(f"GST (5%): ₹{self.calculate_tax()}")
        print(f"Delivery Charge: ₹{self.calculate_delivery_charge()}\n")
        print(f"Final Amount: ₹{self.calculate_final_amount()}")
product1=Product("P101", "Notebook", 80, 3)
product2=Product("P102", "Pen", 20, 5)
product3=Product("P103", "Backpack", 1200, 1)
cart1=ShoppingCart("ORD101", "Amit Sharma", [product1, product2, product3])
cart1.display_order_summary()

