import tkinter as tk
from tkinter import messagebox, ttk

from service import OrderInventoryService


class SwdmsApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("SWDMS Order & Inventory Component")
        self.geometry("1180x760")
        self.minsize(980, 680)

        self.service = OrderInventoryService()
        self.quantity_vars: dict[str, tk.IntVar] = {}
        self.active_order_var = tk.StringVar()
        self.barcode_var = tk.StringVar()
        self.customer_var = tk.StringVar(value="Sarah")
        self.email_var = tk.StringVar(value="sarah@example.com")
        self.address_var = tk.StringVar(value="12 Dizengoff Street, Tel Aviv")

        self._build_ui()
        self.refresh_all()

    def _build_ui(self) -> None:
        self.configure(bg="#f5f7fb")
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#f5f7fb")
        style.configure("Panel.TFrame", background="#ffffff", relief="flat")
        style.configure("TLabel", background="#ffffff", foreground="#15202b", font=("Arial", 10))
        style.configure("Muted.TLabel", background="#ffffff", foreground="#647284", font=("Arial", 9))
        style.configure("Header.TLabel", background="#10252d", foreground="#ffffff", font=("Arial", 20, "bold"))
        style.configure("SmallHeader.TLabel", background="#10252d", foreground="#9fd7d3", font=("Arial", 9))
        style.configure("Title.TLabel", background="#ffffff", foreground="#15202b", font=("Arial", 13, "bold"))
        style.configure("TButton", font=("Arial", 10, "bold"), padding=8)

        header = tk.Frame(self, bg="#10252d", height=94)
        header.pack(fill="x")
        header.pack_propagate(False)
        ttk.Label(header, text="Smart Warehouse & Delivery Management System", style="SmallHeader.TLabel").pack(
            anchor="w", padx=24, pady=(18, 0)
        )
        ttk.Label(header, text="Order & Inventory Backend Component", style="Header.TLabel").pack(
            anchor="w", padx=24, pady=(4, 0)
        )

        root = ttk.Frame(self)
        root.pack(fill="both", expand=True, padx=18, pady=18)
        root.columnconfigure(0, weight=3)
        root.columnconfigure(1, weight=2)
        root.rowconfigure(0, weight=1)
        root.rowconfigure(1, weight=1)

        self._build_order_panel(root)
        self._build_workflow_panel(root)
        self._build_orders_panel(root)
        self._build_activity_panel(root)

    def _panel(self, parent: ttk.Frame, row: int, column: int, columnspan: int = 1) -> ttk.Frame:
        panel = ttk.Frame(parent, style="Panel.TFrame", padding=14)
        panel.grid(row=row, column=column, columnspan=columnspan, sticky="nsew", padx=8, pady=8)
        return panel

    def _build_order_panel(self, parent: ttk.Frame) -> None:
        panel = self._panel(parent, 0, 0)
        panel.columnconfigure(0, weight=1)
        panel.columnconfigure(1, weight=1)

        ttk.Label(panel, text="Create Order", style="Title.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(panel, text="REQ-2, REQ-3, REQ-4, SUC-3", style="Muted.TLabel").grid(row=0, column=1, sticky="e")

        self._labeled_entry(panel, "Customer", self.customer_var, 1, 0)
        self._labeled_entry(panel, "Email", self.email_var, 1, 1)
        self._labeled_entry(panel, "Delivery Address", self.address_var, 2, 0, columnspan=2)

        self.catalog_frame = ttk.Frame(panel, style="Panel.TFrame")
        self.catalog_frame.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=(12, 8))
        panel.rowconfigure(3, weight=1)

        ttk.Button(panel, text="Create & Reserve Order", command=self.create_order).grid(
            row=4, column=0, columnspan=2, sticky="ew"
        )

    def _build_workflow_panel(self, parent: ttk.Frame) -> None:
        panel = self._panel(parent, 0, 1)
        panel.columnconfigure(0, weight=1)
        panel.columnconfigure(1, weight=1)

        ttk.Label(panel, text="Warehouse Workflow", style="Title.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(panel, text="REQ-12 to REQ-18", style="Muted.TLabel").grid(row=0, column=1, sticky="e")

        ttk.Label(panel, text="Active Order").grid(row=1, column=0, columnspan=2, sticky="w", pady=(12, 2))
        self.order_combo = ttk.Combobox(panel, textvariable=self.active_order_var, state="readonly")
        self.order_combo.grid(row=2, column=0, columnspan=2, sticky="ew")

        self._labeled_entry(panel, "Barcode", self.barcode_var, 3, 0, columnspan=2)
        ttk.Button(panel, text="Scan Item", command=self.scan_item).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        ttk.Button(panel, text="Validate Package", command=self.validate_package).grid(row=5, column=0, sticky="ew", pady=(12, 0), padx=(0, 4))
        ttk.Button(panel, text="Generate Label", command=self.generate_label).grid(row=5, column=1, sticky="ew", pady=(12, 0), padx=(4, 0))
        ttk.Button(panel, text="Confirm Delivery", command=self.confirm_delivery).grid(row=6, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        self.label_text = tk.Text(panel, height=7, wrap="word", bg="#fbfdff", fg="#15202b", relief="solid", bd=1)
        self.label_text.grid(row=7, column=0, columnspan=2, sticky="nsew", pady=(12, 0))
        panel.rowconfigure(7, weight=1)

    def _build_orders_panel(self, parent: ttk.Frame) -> None:
        panel = self._panel(parent, 1, 0)
        panel.columnconfigure(0, weight=1)
        ttk.Label(panel, text="Orders", style="Title.TLabel").grid(row=0, column=0, sticky="w")
        self.orders_text = tk.Text(panel, height=14, wrap="word", bg="#fbfdff", fg="#15202b", relief="solid", bd=1)
        self.orders_text.grid(row=1, column=0, sticky="nsew", pady=(10, 0))
        panel.rowconfigure(1, weight=1)

    def _build_activity_panel(self, parent: ttk.Frame) -> None:
        panel = self._panel(parent, 1, 1)
        panel.columnconfigure(0, weight=1)
        ttk.Label(panel, text="Tasks & Notifications", style="Title.TLabel").grid(row=0, column=0, sticky="w")
        self.activity_text = tk.Text(panel, height=14, wrap="word", bg="#fbfdff", fg="#15202b", relief="solid", bd=1)
        self.activity_text.grid(row=1, column=0, sticky="nsew", pady=(10, 0))
        panel.rowconfigure(1, weight=1)

    def _labeled_entry(
        self,
        parent: ttk.Frame,
        label: str,
        variable: tk.StringVar,
        row: int,
        column: int,
        columnspan: int = 1,
    ) -> None:
        frame = ttk.Frame(parent, style="Panel.TFrame")
        frame.grid(row=row, column=column, columnspan=columnspan, sticky="ew", pady=(10, 0), padx=(0 if column == 0 else 8, 0))
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text=label).grid(row=0, column=0, sticky="w")
        ttk.Entry(frame, textvariable=variable).grid(row=1, column=0, sticky="ew", pady=(2, 0))

    def refresh_catalog(self) -> None:
        for child in self.catalog_frame.winfo_children():
            child.destroy()
        self.quantity_vars.clear()

        for row, product in enumerate(self.service.list_products()):
            card = ttk.Frame(self.catalog_frame, style="Panel.TFrame", padding=8)
            card.grid(row=row, column=0, sticky="ew", pady=4)
            card.columnconfigure(1, weight=1)

            qty_var = tk.IntVar(value=0)
            self.quantity_vars[product.product_id] = qty_var

            ttk.Label(card, text=product.name, style="Title.TLabel").grid(row=0, column=0, columnspan=3, sticky="w")
            details = (
                f"{product.category} | {product.warehouse_location} | "
                f"Available {product.available_quantity} | Barcode {product.barcode}"
            )
            ttk.Label(card, text=details, style="Muted.TLabel").grid(row=1, column=0, columnspan=3, sticky="w")
            ttk.Label(card, text="Qty").grid(row=2, column=0, sticky="w", pady=(6, 0))
            ttk.Spinbox(card, from_=0, to=product.available_quantity, textvariable=qty_var, width=8).grid(
                row=2, column=1, sticky="w", pady=(6, 0)
            )
            ttk.Button(card, text="Use Barcode", command=lambda code=product.barcode: self.barcode_var.set(code)).grid(
                row=2, column=2, sticky="e", pady=(6, 0)
            )

    def refresh_orders(self) -> None:
        order_ids = [order.order_id for order in self.service.list_orders()]
        self.order_combo["values"] = order_ids
        if order_ids and self.active_order_var.get() not in order_ids:
            self.active_order_var.set(order_ids[-1])

        lines = []
        for order in self.service.list_orders():
            lines.append(f"{order.order_id} | {order.status.value} | {order.customer_id} | {order.customer_email}")
            lines.append(f"Address: {order.delivery_address}")
            for item in order.items:
                lines.append(f"  - {item.product_name}: scanned {item.scanned_quantity}/{item.quantity}")
            lines.append("")
        self._set_text(self.orders_text, "\n".join(lines) or "No orders yet.")

    def refresh_activity(self) -> None:
        lines = ["Picking Tasks:"]
        for task in self.service.list_picking_tasks():
            lines.append(f"{task.task_id} | Order {task.order_id} | Worker {task.worker_id}")
            lines.append(f"Route: {' -> '.join(task.route_locations)}")
            lines.append("")

        lines.append("Notifications:")
        for notification in reversed(self.service.list_notifications()):
            lines.append(f"- {notification}")
        self._set_text(self.activity_text, "\n".join(lines))

    def refresh_all(self) -> None:
        self.refresh_catalog()
        self.refresh_orders()
        self.refresh_activity()

    def create_order(self) -> None:
        requested_items = {
            product_id: quantity_var.get()
            for product_id, quantity_var in self.quantity_vars.items()
            if quantity_var.get() > 0
        }
        try:
            order = self.service.create_order(
                customer_id=self.customer_var.get().strip() or "Sarah",
                customer_email=self.email_var.get().strip() or "sarah@example.com",
                delivery_address=self.address_var.get().strip() or "Customer address",
                requested_items=requested_items,
            )
            self.active_order_var.set(order.order_id)
            self.refresh_all()
            messagebox.showinfo("Order Created", f"{order.order_id} was created and items were reserved.")
        except ValueError as error:
            messagebox.showerror("Cannot Create Order", str(error))

    def scan_item(self) -> None:
        order_id = self._selected_order_id()
        if not order_id:
            return
        try:
            self.service.scan_item_barcode(order_id, self.barcode_var.get().strip())
            self.refresh_all()
            messagebox.showinfo("Scan Accepted", "Barcode scan was accepted and order status is Processing.")
        except ValueError as error:
            messagebox.showerror("Scan Failed", str(error))

    def validate_package(self) -> None:
        order_id = self._selected_order_id()
        if not order_id:
            return
        try:
            self.service.validate_order_before_packaging(order_id)
            self.refresh_all()
            messagebox.showinfo("Package Validated", "All ordered items were scanned.")
        except ValueError as error:
            messagebox.showerror("Validation Failed", str(error))

    def generate_label(self) -> None:
        order_id = self._selected_order_id()
        if not order_id:
            return
        try:
            label = self.service.generate_shipping_label(order_id)
            self._set_text(
                self.label_text,
                (
                    f"Label: {label.label_id}\n"
                    f"Order: {label.order_id}\n"
                    f"Tracking: {label.tracking_number}\n"
                    f"Customer: {label.customer_email}\n"
                    f"Address: {label.address}"
                ),
            )
            self.refresh_all()
        except ValueError as error:
            messagebox.showerror("Label Failed", str(error))

    def confirm_delivery(self) -> None:
        order_id = self._selected_order_id()
        if not order_id:
            return
        try:
            self.service.confirm_delivery(order_id)
            self.refresh_all()
            messagebox.showinfo("Delivery Confirmed", "Order status changed to Delivered and notification was sent.")
        except ValueError as error:
            messagebox.showerror("Delivery Failed", str(error))

    def _selected_order_id(self) -> str | None:
        order_id = self.active_order_var.get()
        if not order_id:
            messagebox.showwarning("No Active Order", "Create or select an order first.")
            return None
        return order_id

    def _set_text(self, widget: tk.Text, value: str) -> None:
        widget.configure(state="normal")
        widget.delete("1.0", tk.END)
        widget.insert(tk.END, value)
        widget.configure(state="disabled")


if __name__ == "__main__":
    app = SwdmsApp()
    app.mainloop()
