import copy


class DeliveryAddress:
    def __init__(self, city, street, building_number):
        if city.strip() == "" or street.strip() == "":
            raise ValueError("Address cannot be empty")
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return str(self.building_number) + " " + self.street + ", " + self.city


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.set_description(description)
        self.set_weight(weight)
        self.__set_delivery_fee(delivery_fee)
        self.set_destination(destination)

    # getter بس يعني read-only
    def get_tracking_code(self):
        return self.__tracking_code

    def get_description(self):
        return self.__description

    def set_description(self, value):
        if value.strip() == "":
            raise ValueError("Description cannot be empty")
        self.__description = value

    def get_weight(self):
        return self.__weight

    def set_weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0")
        self.__weight = value

    def get_delivery_fee(self):
        return self.__delivery_fee

    # private setter
    def __set_delivery_fee(self, value):
        if value <= 0:
            raise ValueError("Delivery fee must be greater than 0")
        self.__delivery_fee = value

    def get_destination(self):
        return self.__destination

    def set_destination(self, value):
        if value is None:
            raise ValueError("Destination cannot be empty")
        self.__destination = value

    def get_estimated_cost(self):
        return self.__delivery_fee + self.__weight * 5

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)

    # الولاد بيعدلوا عليها
    def print_extra(self):
        pass

    def print_shipment(self):
        print("Tracking Code :", self.__tracking_code)
        print("Description   :", self.__description)
        print("Weight        :", self.__weight, "KG")
        print("Delivery Fee  :", self.__delivery_fee, "EGP")
        print("Destination   :", self.__destination.get_full_address())
        self.print_extra()
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")


class StandardShipment(Shipment):
    def print_shipment(self):
        print("Standard Shipment\n")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.set_extra_fee(extra_fee)

    def get_extra_fee(self):
        return self.__extra_fee

    def set_extra_fee(self, value):
        if value < 0:
            raise ValueError("Extra fee must be >= 0")
        self.__extra_fee = value

    def get_estimated_cost(self):
        return self.get_delivery_fee() + self.get_weight() * 5 + self.__extra_fee

    def print_extra(self):
        print("Extra Fee     :", self.__extra_fee, "EGP")

    def print_shipment(self):
        print("Express Shipment\n")
        super().print_shipment()


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.set_country(country)
        self.set_customs_fee(customs_fee)

    def get_country(self):
        return self.__country

    def set_country(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Country cannot be empty")
        self.__country = value

    def get_customs_fee(self):
        return self.__customs_fee

    def set_customs_fee(self, value):
        if value < 0:
            raise ValueError("Customs fee must be >= 0")
        self.__customs_fee = value

    def get_estimated_cost(self):
        return self.get_delivery_fee() + self.get_weight() * 5 + self.__customs_fee

    def print_extra(self):
        print("Destination Country :", self.__country)
        print("Customs Fee         :", self.__customs_fee, "EGP")

    def print_shipment(self):
        print("International Shipment\n")
        super().print_shipment()


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = [None] * 20

    # indexer
    def get_shipment(self, index):
        if 0 <= index < 20:
            return self.__shipments[index]
        return None

    def set_shipment(self, index, shipment):
        if 0 <= index < 20:
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def find_shipment(self, code):
        for s in self.__shipments:
            if s is not None and s.get_tracking_code() == code:
                return s
        return None

    def remove_shipment(self, code):
        for i in range(20):
            s = self.__shipments[i]
            if s is not None and s.get_tracking_code() == code:
                self.__shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print("=" * 40)
        print("Delivery Center :", self.center_name)
        print("=" * 40)
        for s in self.__shipments:
            if s is not None:
                s.print_shipment()
                print("-" * 40)


# بتقرا الداتا اللي مشتركة بين الـ 3 شحنات
def read_common():
    code = input("Tracking code: ")
    desc = input("Description: ")
    weight = int(input("Weight: "))
    fee = int(input("Delivery fee: "))
    city = input("City: ")
    street = input("Street: ")
    building = int(input("Building number: "))
    return code, desc, weight, fee, DeliveryAddress(city, street, building)


# Main
center = DeliveryCenter(input("Enter Delivery Center Name: "))

print("--- Standard Shipment ---")
code, desc, weight, fee, address = read_common()
s1 = StandardShipment(code, desc, weight, fee, address)

print("--- Express Shipment ---")
code, desc, weight, fee, address = read_common()
extra = int(input("Extra fee: "))
s2 = ExpressShipment(code, desc, weight, fee, address, extra)

print("--- International Shipment ---")
code, desc, weight, fee, address = read_common()
country = input("Destination country: ")
customs = int(input("Customs fee: "))
s3 = InternationalShipment(code, desc, weight, fee, address, country, customs)

for s in [s1, s2, s3]:
    if center.add_shipment(s):
        print("Shipment Added Successfully.")

center.print_all_shipments()

found = center.find_shipment(input("Enter tracking code to search: "))
if found is not None:
    found.print_shipment()
else:
    print("Shipment not found.")

if center.remove_shipment(input("Enter tracking code to remove: ")):
    print("Shipment removed.")
else:
    print("Shipment not found.")

center.print_all_shipments()

# copy demo
print("\n--- Address copy demo ---")
a1 = DeliveryAddress("Cairo", "Tahrir St", 10)
a2 = a1                 # نفس الـ object
a2.city = "Giza"
print("a1:", a1.get_full_address())
print("a2:", a2.get_full_address())

b1 = DeliveryAddress("Cairo", "Tahrir St", 10)
b2 = copy.copy(b1)      # نسخة جديدة
b2.city = "Giza"
print("b1:", b1.get_full_address())
print("b2:", b2.get_full_address())
