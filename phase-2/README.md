# SWDMS Order & Inventory Backend Component

## Summary

This is a Python implementation of one complete backend component for the Smart Warehouse & Delivery Management System (SWDMS).

The selected component is the **Order & Inventory Backend Service** from the SAD component diagram. It supports catalog stock display, order creation, stock reservation, picking task creation, barcode scanning, order status updates, packaging validation, shipping label generation, delivery confirmation, and notifications.

The UI is built with Python `tkinter`.

## How to Run

Run the desktop UI:

```bash
python app.py
```

If your machine uses the Python launcher on Windows:

```powershell
py app.py
```

Run the command-line demo:

```bash
python cli_demo.py
```

## Files

```text
swdms-order-inventory-python/
  app.py          # Python tkinter UI
  cli_demo.py     # Small non-UI demo
  models.py       # Product, Order, OrderItem, PickingTask, ShippingLabel
  service.py      # Backend component public methods and business logic
  README.md
```

## Main Public Service Methods

The backend component is implemented in `OrderInventoryService` inside `service.py`.

```python
list_products()
view_stock(product_id)
create_order(customer_id, customer_email, delivery_address, requested_items)
reserve_items(order_id)
scan_item_barcode(order_id, barcode)
update_order_status(order_id, status)
validate_order_before_packaging(order_id)
generate_shipping_label(order_id)
confirm_delivery(order_id)
list_orders()
list_picking_tasks()
list_notifications()
```

These methods represent the services that this backend component provides to the customer application, warehouse dashboard, picking/scanning app, driver app, database layer, and notification service.

## Requirements and Use Cases Covered

| Requirement | Use Case | Code Support |
| --- | --- | --- |
| REQ-2 | SUC-2 | Real-time stock display with available and reserved quantities |
| REQ-3 | SUC-3 | Online order creation |
| REQ-4 | SUC-4 | Reservation of selected clothing items |
| REQ-5 | SUC-5 | Order details stored in backend service memory |
| REQ-9 | SUC-9 | Picking task assignment |
| REQ-10 | SUC-10 | Picking task notification |
| REQ-11 | SUC-11 | Picking route locations |
| REQ-12 | SUC-12 | Clothing item barcode scan |
| REQ-13 | SUC-13 | Order status update to Processing |
| REQ-14 | SUC-14 | Validation before packaging |
| REQ-15 | SUC-15 | Shipping label generation |
| REQ-17 | SUC-17 | Delivery confirmation |
| REQ-18 | SUC-18 | Customer delivery notification |

## Demo Workflow

1. Choose quantities from the product catalog.
2. Click **Create & Reserve Order**.
3. Select the active order.
4. Click **Use Barcode** for a product, then click **Scan Item**.
5. Scan all ordered items.
6. Click **Validate Package**.
7. Click **Generate Label**.
8. Click **Confirm Delivery**.

The UI updates the orders, picking tasks, shipping label, and notifications after each action.

## Notes

This component uses in-memory storage to keep the assignment focused on component behavior. A real SWDMS deployment would replace the dictionaries in `OrderInventoryService` with database repositories connected to PostgreSQL, MySQL, or another DBMS shown in the SAD.
