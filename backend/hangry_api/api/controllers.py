class Delivery:
    @staticmethod
    def calculate(order, distance):
        items = sum(item.quantity for item in order)
        if items > 10 and distance > 5:
            return 7.50
        if items > 5 and distance > 3:
            return 5.00
        return 3.50


class Subtotal:
    @staticmethod
    def calculate(order):
        return sum(item.quantity * item.item.price for item in order)


class Tax:
    @staticmethod
    def calculate(subtotal, delivery_fee):
        tax = (subtotal + delivery_fee) * 0.0825
        return round(tax, 2) if round(tax, 2) > 0 else 0


class Total:
    @staticmethod
    def calculate(order, delivery_fee):
        subtotal = Subtotal.calculate(order)
        total = (subtotal + delivery_fee) * 1.0825
        return round(total, 2) if round(total, 2) > 0 else 0
