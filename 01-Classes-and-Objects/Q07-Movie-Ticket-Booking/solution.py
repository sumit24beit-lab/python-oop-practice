class MovieTicketBooking:
    def __init__(self, booking_id, customer_name, seat_category, ticket_price, number_of_tickets, is_weekend):
        self.booking_id=booking_id
        self.customer_name=customer_name
        self.seat_category=seat_category
        self.ticket_price=ticket_price
        self.number_of_tickets=number_of_tickets
        self.is_weekend=is_weekend
    def calculate_ticket_charge(self):
            return self.ticket_price * self.number_of_tickets
    def calculate_weekend_surcharge(self):
        if self.is_weekend :
            return self.calculate_ticket_charge() * (20/100)
        else:
            return 0 
    def calculate_group_discount(self):
        if(self.number_of_tickets >= 5):
            return self.calculate_ticket_charge() * (10/100)
        else:
            return 0
    def calculate_convenience_fee(self):
        return 20 * self.number_of_tickets
    def calculate_final_amount(self):
        return self.calculate_ticket_charge() + self.calculate_weekend_surcharge() - self.calculate_group_discount() + self.calculate_convenience_fee()
    def display_booking_details(self):
        print("Booking ID: ", self.booking_id)
        print("Customer Name: ", self.customer_name)
        print("Seat Category: ", self.seat_category)
        print("Number of Tickets: ", self.number_of_tickets)
        print(f"Weekend Booking: {self.is_weekend}\n")
        print(f"Ticket Charges: ₹{self.calculate_ticket_charge()}")
        print(f"Weekend Surcharge: ₹{self.calculate_weekend_surcharge()}")
        print(f"Group Discount: ₹{self.calculate_group_discount()}")
        print(f"Convenience Fee: ₹{self.calculate_convenience_fee()}")
        print(f"Final Amount: ₹{self.calculate_final_amount()}")
booking1=MovieTicketBooking("M101", "Amit Sharma", "Gold", 220, 3, False)
booking2=MovieTicketBooking("M102", "Priya Patil", "Platinum", 300, 5, True)
booking3=MovieTicketBooking("M103", "Rahul Verma", "Silver", 150, 2, True)
print("========== MOVIE TICKET BOOKING SYSTEM ==========\n")
booking1.display_booking_details()
print("\n-------------------------------------------------\n")
booking2.display_booking_details()
print("\n-------------------------------------------------\n")
booking3.display_booking_details()

