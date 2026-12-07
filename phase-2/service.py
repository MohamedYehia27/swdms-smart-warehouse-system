from __future__ import annotations

from uuid import uuid4

from models import Order, OrderItem, OrderStatus, PickingTask, Product, ShippingLabel


class OrderInventoryService:
    """Backend component for SWDMS order, inventory, picking, and delivery status operations."""

    def __init__(self) -> None:
        self.products: dict[str, Product] = {}
        self.orders: dict[str, Order] = {}
        self.picking_tasks: dict[str, PickingTask] = {}
        self.shipping_labels: dict[str, ShippingLabel] = {}
        self.notifications: list[str] = []
        self._seed_products()

    def list_products(self) -> list[Product]:
        return list(self.products.values())

    def view_stock(self, product_id: str) -> Product:
        if product_id not in self.products:
            raise ValueError(f"Product not found: {product_id}")
        return self.products[product_id]

    def create_order(
        self,
        customer_id: str,
        customer_email: str,
        delivery_address: str,
        requested_items: dict[str, int],
    ) -> Order:
        if not requested_items:
            raise ValueError("Order must include at least one item.")

        order_items: list[OrderItem] = []
        for product_id, quantity in requested_items.items():
            product = self.view_stock(product_id)
            if quantity <= 0:
                raise ValueError(f"Quantity must be positive for {product.name}.")
            if product.available_quantity < quantity:
                raise ValueError(f"Not enough stock for {product.name}.")
            order_items.append(
                OrderItem(
                    product_id=product.product_id,
                    product_name=product.name,
                    barcode=product.barcode,
                    quantity=quantity,
                )
            )

        order = Order(
            order_id=f"ORD-{self._short_id()}",
            customer_id=customer_id,
            customer_email=customer_email,
            delivery_address=delivery_address,
            items=order_items,
        )
        self.orders[order.order_id] = order
        self.reserve_items(order.order_id)
        self._create_picking_task(order)
        self.notifications.append(f"Order {order.order_id} was created and sent to cloud backend services.")
        return order

    def reserve_items(self, order_id: str) -> Order:
        order = self._get_order(order_id)
        if order.status != OrderStatus.CREATED:
            return order

        for item in order.items:
            self.view_stock(item.product_id).reserve(item.quantity)
        order.status = OrderStatus.RESERVED
        self.notifications.append(f"Reserved items for {order_id}.")
        return order

    def scan_item_barcode(self, order_id: str, barcode: str) -> Order:
        order = self._get_order(order_id)
        matched_item = next(
            (item for item in order.items if item.barcode == barcode and not item.fully_scanned),
            None,
        )
        if matched_item is None:
            raise ValueError("Barcode does not match an unscanned item in this order.")

        matched_item.scan_one()
        self.view_stock(matched_item.product_id).complete_picking(1)
        order.status = OrderStatus.PROCESSING
        self.notifications.append(
            f"Scanned {matched_item.product_name} for {order_id}; order status is Processing."
        )
        return order

    def update_order_status(self, order_id: str, status: OrderStatus) -> Order:
        order = self._get_order(order_id)
        order.status = status
        self.notifications.append(f"Order {order_id} status updated to {status.value}.")
        return order

    def validate_order_before_packaging(self, order_id: str) -> bool:
        order = self._get_order(order_id)
        if not order.all_items_scanned:
            raise ValueError("Order cannot be packaged before every item is scanned.")
        self.notifications.append(f"Order {order_id} passed packaging validation.")
        return True

    def generate_shipping_label(self, order_id: str) -> ShippingLabel:
        self.validate_order_before_packaging(order_id)
        order = self.update_order_status(order_id, OrderStatus.PACKAGED)
        label = ShippingLabel(
            label_id=f"LBL-{self._short_id()}",
            order_id=order.order_id,
            customer_email=order.customer_email,
            address=order.delivery_address,
            tracking_number=f"TRK-{self._short_id()}{self._short_id()}",
        )
        self.shipping_labels[order_id] = label
        self.notifications.append(f"Generated shipping label {label.label_id} for {order_id}.")
        return label

    def confirm_delivery(self, order_id: str) -> Order:
        order = self._get_order(order_id)
        if order_id not in self.shipping_labels:
            raise ValueError("Delivery cannot be confirmed before a shipping label is generated.")
        order.status = OrderStatus.DELIVERED
        self.notifications.append(
            f"Delivery confirmed for {order_id}. Customer notification sent to {order.customer_email}."
        )
        return order

    def list_orders(self) -> list[Order]:
        return list(self.orders.values())

    def list_picking_tasks(self) -> list[PickingTask]:
        return list(self.picking_tasks.values())

    def list_notifications(self) -> list[str]:
        return list(self.notifications)

    def _get_order(self, order_id: str) -> Order:
        if order_id not in self.orders:
            raise ValueError(f"Order not found: {order_id}")
        return self.orders[order_id]

    def _create_picking_task(self, order: Order) -> PickingTask:
        route_locations = sorted(
            {self.view_stock(item.product_id).warehouse_location for item in order.items}
        )
        task = PickingTask(
            task_id=f"PICK-{self._short_id()}",
            order_id=order.order_id,
            worker_id="Marcus",
            route_locations=route_locations,
        )
        self.picking_tasks[task.task_id] = task
        self.notifications.append(f"Picking task {task.task_id} assigned to {task.worker_id}.")
        return task

    def _seed_products(self) -> None:
        products = [
            Product("P-100", "Classic White Shirt", "Shirts", "BAR-SHIRT-100", 29.90, 18, "Aisle A / Rack 04"),
            Product("P-200", "Slim Black Pants", "Pants", "BAR-PANTS-200", 54.50, 12, "Aisle B / Rack 02"),
            Product("P-300", "Summer Floral Dress", "Dresses", "BAR-DRESS-300", 74.00, 8, "Aisle C / Rack 01"),
            Product("P-400", "Running Sneakers", "Shoes", "BAR-SHOES-400", 89.99, 10, "Aisle D / Rack 07"),
            Product("P-500", "Leather Belt", "Accessories", "BAR-BELT-500", 24.00, 20, "Aisle E / Rack 03"),
        ]
        self.products = {product.product_id: product for product in products}

    def _short_id(self) -> str:
        return uuid4().hex[:8].upper()
