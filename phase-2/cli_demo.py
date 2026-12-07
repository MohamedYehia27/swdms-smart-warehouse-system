from service import OrderInventoryService


def main() -> None:
    service = OrderInventoryService()
    print("Initial catalog:")
    for product in service.list_products():
        print(f"- {product.product_id}: {product.name}, available={product.available_quantity}, barcode={product.barcode}")

    order = service.create_order(
        customer_id="Sarah",
        customer_email="sarah@example.com",
        delivery_address="12 Dizengoff Street, Tel Aviv",
        requested_items={"P-100": 1, "P-500": 1},
    )
    print(f"\nCreated order: {order.order_id}, status={order.status.value}")

    service.scan_item_barcode(order.order_id, "BAR-SHIRT-100")
    service.scan_item_barcode(order.order_id, "BAR-BELT-500")
    print(f"After scanning: status={order.status.value}")

    service.validate_order_before_packaging(order.order_id)
    label = service.generate_shipping_label(order.order_id)
    print(f"Generated label: {label.label_id}, tracking={label.tracking_number}")

    service.confirm_delivery(order.order_id)
    print(f"After delivery: status={order.status.value}")

    print("\nNotifications:")
    for notification in service.list_notifications():
        print(f"- {notification}")


if __name__ == "__main__":
    main()
