class VehicleRental:
  def __init__(self, rental_id, customer_name, vehicle_type, daily_rent, rental_days, total_kilometers):
    self.rental_id=rental_id
    self.customer_name=customer_name
    self.vehicle_type=vehicle_type
    self.daily_rent=daily_rent
    self.rental_days=rental_days
    self.total_kilometers=total_kilometers
  def calculate_rental_charge(self):
    return self.daily_rent * self.rental_days
  def calculate_extra_km_charge(self):
    included_km = self.rental_days * 100
    extra_km = self.total_kilometers - included_km
    if (extra_km > 0):
      return extra_km * 12
    else:
      return 0
  def calculate_discount(self):
    if(self.rental_days >= 7):
      return self.calculate_rental_charge() * (10/100)
    else:
      return 0
  def calculate_final_amount(self):
    return self.calculate_rental_charge() + self.calculate_extra_km_charge() - self.calculate_discount()
  def display_rental_details(self):
    print("Rental ID: ", self.rental_id)
    print("Customer Name: ", self.customer_name)
    print("Vehicle Type: ", self.vehicle_type)
    print("Rental Days: ", self.rental_days)
    print(f"Total Kilometres: {self.total_kilometers}\n")
    print(f"Rental Charge: ₹{self.calculate_rental_charge()}")
    print(f"Extra KM Charge: ₹{self.calculate_extra_km_charge()}")
    print(f"Discount: ₹{self.calculate_discount()}")
    print(f"Final Amount: ₹{self.calculate_final_amount()}")
rental1 = VehicleRental("R101", "Amit Sharma", "Hatchback", 1500, 3, 250)
rental2 = VehicleRental("R102", "Priya Patil", "SUV", 3000, 5, 600)
rental3 = VehicleRental("R103", "Rahul Verma", "Sedan", 2000, 7, 850)
print("========== VEHICLE RENTAL SYSTEM ==========\n")
rental1.display_rental_details()
print("\n---------------------------------------------\n")
rental2.display_rental_details()
print("\n---------------------------------------------\n")
rental3.display_rental_details()