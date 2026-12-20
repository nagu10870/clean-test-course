from api.controllers import Tax


def test_tax_uses_updated_default_delivery_fee():
    subtotal = 15
    delivery_fee = 3.50

    tax = Tax.calculate(subtotal, delivery_fee)

    assert tax == 1.53
