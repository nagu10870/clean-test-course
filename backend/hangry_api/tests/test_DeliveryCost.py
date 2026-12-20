from django_mock_queries.query import MockModel, MockSet

from api.controllers import Delivery


def make_order(*quantities):
    order = MockSet()
    for quantity in quantities:
        order.add(MockModel(quantity=quantity))
    return order


def test_default_delivery_fee_is_3_50_for_small_orders():
    assert Delivery.calculate(make_order(2, 2), distance=3) == 3.50


def test_default_delivery_fee_is_3_50_when_distance_is_short():
    assert Delivery.calculate(make_order(5, 5, 5), distance=3) == 3.50


def test_delivery_fee_is_5_for_medium_orders_and_distance():
    assert Delivery.calculate(make_order(2, 2, 2), distance=4) == 5.00


def test_delivery_fee_is_7_50_for_large_orders_and_distance():
    assert Delivery.calculate(make_order(5, 5, 5), distance=6) == 7.50


def test_delivery_fee_is_3_50_at_item_threshold():
    assert Delivery.calculate(make_order(2, 2, 1), distance=4) == 3.50


def test_delivery_fee_is_3_50_at_distance_threshold():
    assert Delivery.calculate(make_order(2, 2, 2), distance=3) == 3.50
