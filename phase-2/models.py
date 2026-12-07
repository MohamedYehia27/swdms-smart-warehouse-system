from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class OrderStatus(Enum):
    CREATED = "CREATED"
    RESERVED = "RESERVED"
    PROCESSING = "PROCESSING"
    PACKAGED = "PACKAGED"
    DELIVERED = "DELIVERED"


@dataclass
class Product:
    product_id: str
    name: str
    category: str
    barcode: str
    price: float
    stock_quantity: int
    warehouse_location: str
    reserved_quantity: int = 0

    @property
    def available_quantity(self) -> int:
        return self.stock_quantity - self.reserved_quantity

    def reserve(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if self.available_quantity < quantity:
            raise ValueError(f"Not enough available stock for {self.name}.")
        self.reserved_quantity += quantity

    def complete_picking(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if self.reserved_quantity < quantity or self.stock_quantity < quantity:
            raise ValueError(f"Cannot complete picking for {self.name}.")
        self.reserved_quantity -= quantity
        self.stock_quantity -= quantity


@dataclass
class OrderItem:
    product_id: str
    product_name: str
    barcode: str
    quantity: int
    scanned_quantity: int = 0

    @property
    def fully_scanned(self) -> bool:
        return self.scanned_quantity >= self.quantity

    def scan_one(self) -> None:
        if self.fully_scanned:
            raise ValueError(f"{self.product_name} is already fully scanned.")
        self.scanned_quantity += 1


@dataclass
class Order:
    order_id: str
    customer_id: str
    customer_email: str
    delivery_address: str
    items: list[OrderItem]
    status: OrderStatus = OrderStatus.CREATED
    created_at: datetime = field(default_factory=datetime.now)

    @property
    def all_items_scanned(self) -> bool:
        return all(item.fully_scanned for item in self.items)


@dataclass
class PickingTask:
    task_id: str
    order_id: str
    worker_id: str
    route_locations: list[str]


@dataclass
class ShippingLabel:
    label_id: str
    order_id: str
    customer_email: str
    address: str
    tracking_number: str
