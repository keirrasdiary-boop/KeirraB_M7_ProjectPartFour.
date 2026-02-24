import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime


# ITEM CLASS DEFINITION
class Item:
    """Represents a single inventory item with validation."""
    
    def __init__(self, name, category, quantity, price):
        """
        Initialize an item with validated properties.
        
        Parameters:
        - name: The name of the item (string)
        - category: The category of the item (string)
        - quantity: The quantity in stock (integer)
        - price: The price of the item (float)
        """
        self._name = name.title()
        self._category = category.title()
        
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        self._quantity = quantity
        
        if price < 0:
            raise ValueError("Price cannot be negative")
        self._price = price
    
    @property
    def name(self):
        """Returns the item's name."""
        return self._name
    
    @property
    def category(self):
        """Returns the item's category."""
        return self._category
    
    @category.setter
    def category(self, value):
        """Allows updating category with automatic Title Case formatting."""
        self._category = value.title()
    
    @property
    def quantity(self):
        """Returns the item's quantity."""
        return self._quantity
    
    @quantity.setter
    def quantity(self, value):
        """Allows updating quantity with validation (no negative values)."""
        if value < 0:
            raise ValueError("Quantity cannot be negative")
        self._quantity = value
    
    @property
    def price(self):
        """Returns the item's price."""
        return self._price
    
    @price.setter
    def price(self, value):
        """Allows updating price with validation (no negative values)."""
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value
    
    def calculate_total_value(self):
        """
        Calculates the total value of this item in inventory.
        Returns: quantity × price
        """
        return self._quantity * self._price
    
    def __str__(self):
        """Returns a formatted string representation of the item."""
        return f"{self.name:<20} {self.category:<12} {self.quantity:<10} ${self.price:<9.2f}"


# INVENTORY CLASS DEFINITION
class Inventory:
    """Manages a collection of Item objects."""
    
    def __init__(self):
        """Initialize an empty inventory."""
        self._items = {}
    
    def _normalize_name(self, name):
        """Convert name to title case for consistent searching."""
        return name.title()
    
    def add_item(self, name, category, quantity, price, silent=False):
        """Add a new item to the inventory."""
        normalized_name = self._normalize_name(name)
        
        if normalized_name in self._items:
            if not silent:
                messagebox.showerror("Error", f"'{normalized_name}' already exists in inventory!")
            return False
        
        try:
            new_item = Item(name, category, quantity, price)
            self._items[normalized_name] = new_item
            if not silent:
                messagebox.showinfo("Success", f"'{new_item.name}' has been added to inventory!")
            return True
        except ValueError as e:
            if not silent:
                messagebox.showerror("Error", str(e))
            return False
    
    def remove_item(self, name):
        """Remove an item from inventory."""
        normalized_name = self._normalize_name(name)
        
        if normalized_name not in self._items:
            messagebox.showerror("Error", f"'{name}' not found in inventory!")
            return False
        
        del self._items[normalized_name]
        messagebox.showinfo("Success", f"'{normalized_name}' has been removed from inventory.")
        return True
    
    def update_item(self, name, category=None, quantity=None, price=None):
        """Update an existing item's details."""
        normalized_name = self._normalize_name(name)
        
        if normalized_name not in self._items:
            messagebox.showerror("Error", f"'{name}' not found in inventory!")
            return False
        
        item = self._items[normalized_name]
        
        try:
            if category is not None:
                item.category = category
            if quantity is not None:
                item.quantity = quantity
            if price is not None:
                item.price = price
            
            return True
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return False
    
    def search_item(self, name):
        """Search for an item by name and return it."""
        normalized_name = self._normalize_name(name)
        return self._items.get(normalized_name)
    
    def get_all_items(self):
        """Return all items sorted by name."""
        return sorted(self._items.values(), key=lambda x: x.name)
    
    def get_item_count(self):
        """Return the total number of items in inventory."""
        return len(self._items)
    
    def get_item(self, name):
        """Get an item object by name."""
        normalized_name = self._normalize_name(name)
        return self._items.get(normalized_name)


# CATEGORY SELECTION DIALOG
class CategoryDialog(tk.Toplevel):
    """Dialog for selecting a category for new items."""
    
    def __init__(self, parent, item_name):
        """Initialize the category selection dialog."""
        super().__init__(parent)
        self.title(f"Select Category for {item_name}")
        self.geometry("300x450")
        self.result = None
        
        self.transient(parent)
        self.grab_set()
        
        title_label = ttk.Label(self, text=f"'{item_name}' is not in inventory.\nSelect a category:", 
                               font=('Arial', 11))
        title_label.pack(pady=15)
        
        categories = [
            "Fruits",
            "Vegetables", 
            "Dairy",
            "Bakery",
            "Meat",
            "Beverage",
            "Pantry",
            "Produce",
            "Frozen Food",
            "Snacks",
            "Condiments"
        ]
        
        self.category_var = tk.StringVar(value="Frozen Food")
        
        for category in categories:
            radio = ttk.Radiobutton(self, text=category, variable=self.category_var, value=category)
            radio.pack(anchor=tk.W, padx=30, pady=3)
        
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="OK", command=self.ok_clicked).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.cancel_clicked).pack(side=tk.LEFT, padx=5)
        
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (self.winfo_width() // 2)
        y = (self.winfo_screenheight() // 2) - (self.winfo_height() // 2)
        self.geometry(f"+{x}+{y}")
    
    def ok_clicked(self):
        """Handle OK button click."""
        self.result = self.category_var.get()
        self.destroy()
    
    def cancel_clicked(self):
        """Handle Cancel button click."""
        self.result = None
        self.destroy()


# PAYMENT DIALOG
class PaymentDialog(tk.Toplevel):
    """Dialog for selecting payment method."""
    
    def __init__(self, parent, total_amount):
        """Initialize the payment dialog."""
        super().__init__(parent)
        self.title("Payment Method")
        self.geometry("350x250")
        self.result = None
        
        self.transient(parent)
        self.grab_set()
        
        title_label = ttk.Label(self, text="Select Payment Method", font=('Arial', 14, 'bold'))
        title_label.pack(pady=20)
        
        amount_label = ttk.Label(self, text=f"Total Amount: ${total_amount:.2f}", font=('Arial', 12))
        amount_label.pack(pady=10)
        
        self.payment_var = tk.StringVar(value="Card")
        
        card_radio = ttk.Radiobutton(self, text="Card", variable=self.payment_var, value="Card")
        card_radio.pack(pady=10)
        
        cash_radio = ttk.Radiobutton(self, text="Cash", variable=self.payment_var, value="Cash")
        cash_radio.pack(pady=10)
        
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Complete Payment", command=self.complete_payment).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.cancel_payment).pack(side=tk.LEFT, padx=5)
        
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (self.winfo_width() // 2)
        y = (self.winfo_screenheight() // 2) - (self.winfo_height() // 2)
        self.geometry(f"+{x}+{y}")
    
    def complete_payment(self):
        """Handle payment completion."""
        self.result = self.payment_var.get()
        self.destroy()
    
    def cancel_payment(self):
        """Handle payment cancellation."""
        self.result = None
        self.destroy()


# RECEIPT DIALOG
class ReceiptDialog(tk.Toplevel):
    """Dialog for displaying receipt."""
    
    def __init__(self, parent, cart_items, payment_method):
        """Initialize the receipt dialog."""
        super().__init__(parent)
        self.title("Receipt")
        self.geometry("500x600")
        
        self.transient(parent)
        self.grab_set()
        
        text_frame = ttk.Frame(self)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.receipt_text = tk.Text(text_frame, wrap=tk.WORD, yscrollcommand=scrollbar.set, 
                                    font=('Courier', 10))
        self.receipt_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.receipt_text.yview)
        
        self.generate_receipt(cart_items, payment_method)
        
        self.receipt_text.config(state=tk.DISABLED)
        
        ttk.Button(self, text="Close", command=self.destroy).pack(pady=10)
        
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (self.winfo_width() // 2)
        y = (self.winfo_screenheight() // 2) - (self.winfo_height() // 2)
        self.geometry(f"+{x}+{y}")
    
    def generate_receipt(self, cart_items, payment_method):
        """Generate the receipt text."""
        receipt = ""
        receipt += "=" * 50 + "\n"
        receipt += "          NOSH & NIBBLES GROCERY STORE\n"
        receipt += "=" * 50 + "\n\n"
        
        now = datetime.now()
        receipt += f"Date: {now.strftime('%B %d, %Y')}\n"
        receipt += f"Time: {now.strftime('%I:%M:%S %p')}\n"
        receipt += "-" * 50 + "\n\n"
        
        receipt += f"{'Item':<25} {'Qty':<5} {'Price':<10} {'Total':<10}\n"
        receipt += "-" * 50 + "\n"
        
        subtotal = 0
        for item_name, quantity, price in cart_items:
            item_total = quantity * price
            subtotal += item_total
            receipt += f"{item_name:<25} {quantity:<5} ${price:<9.2f} ${item_total:<9.2f}\n"
        
        receipt += "-" * 50 + "\n"
        
        tax_rate = 0.08
        tax = subtotal * tax_rate
        total = subtotal + tax
        
        receipt += f"\n{'Subtotal:':<40} ${subtotal:>8.2f}\n"
        receipt += f"{'Tax (8%):':<40} ${tax:>8.2f}\n"
        receipt += f"{'Total:':<40} ${total:>8.2f}\n\n"
        receipt += "-" * 50 + "\n"
        receipt += f"Payment Method: {payment_method}\n"
        receipt += "-" * 50 + "\n\n"
        receipt += "       Thank you for shopping at Nosh & Nibbles!\n"
        receipt += "              Please come again!\n"
        receipt += "=" * 50 + "\n"
        
        self.receipt_text.insert(tk.END, receipt)


# MAIN GUI APPLICATION
class NoshAndNibblesApp:
    """Main application combining inventory management and shopping cart."""
    
    def __init__(self, root):
        """Initialize the application."""
        self.root = root
        self.root.title("Nosh & Nibbles - Inventory & Shopping System")
        self.root.geometry("900x750")
        
        self.inventory = Inventory()
        self._load_initial_inventory()
        
        self.cart_data = []
        
        self.create_menu()
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.create_inventory_tab()
        self.create_shopping_tab()
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
    
    def _load_initial_inventory(self):
        """Load initial inventory items."""
        initial_items = [
            ("Apple", "Fruit", 50, 0.50),
            ("Bacon", "Meat", 25, 4.50),
            ("Banana", "Fruit", 100, 0.30),
            ("Bread", "Bakery", 30, 2.00),
            ("Carrots", "Produce", 60, 1.00),
            ("Chicken Breast", "Meat", 50, 5.00),
            ("Coffee", "Beverage", 20, 8.00),
            ("Eggs", "Dairy", 40, 2.50),
            ("Ground Beef", "Meat", 40, 4.00),
            ("Lettuce", "Produce", 40, 1.50),
            ("Milk", "Dairy", 25, 3.00),
            ("Orange Juice", "Beverage", 30, 4.00),
            ("Peanut Butter", "Pantry", 25, 3.00),
            ("Rice", "Pantry", 100, 1.20),
        ]
        
        for name, category, quantity, price in initial_items:
            self.inventory.add_item(name, category, quantity, price, silent=True)
    
    def create_menu(self):
        """Create the menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New Order", command=self.new_order)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_application)
        menubar.add_cascade(label="File", menu=file_menu)
        
        inventory_menu = tk.Menu(menubar, tearoff=0)
        inventory_menu.add_command(label="Add Item", command=self.add_item_dialog)
        inventory_menu.add_command(label="Update Item", command=self.update_item_dialog)
        inventory_menu.add_command(label="Remove Item", command=self.remove_item_dialog)
        inventory_menu.add_command(label="Search Item", command=self.search_item_dialog)
        menubar.add_cascade(label="Inventory", menu=inventory_menu)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
        menubar.add_cascade(label="Help", menu=help_menu)
    
    def create_inventory_tab(self):
        """Create the inventory management tab."""
        inventory_frame = ttk.Frame(self.notebook)
        self.notebook.add(inventory_frame, text="Inventory Management")
        
        title_label = ttk.Label(inventory_frame, text="Nosh & Nibbles Inventory", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        button_frame = ttk.Frame(inventory_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Add Item", command=self.add_item_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Update Item", command=self.update_item_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Remove Item", command=self.remove_item_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Search Item", command=self.search_item_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Refresh", command=self.refresh_inventory_display).pack(side=tk.LEFT, padx=5)
        
        tree_frame = ttk.Frame(inventory_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")
        
        self.inventory_tree = ttk.Treeview(tree_frame, 
                                          columns=("Name", "Category", "Quantity", "Price", "Total Value"),
                                          show="headings",
                                          yscrollcommand=vsb.set,
                                          xscrollcommand=hsb.set)
        
        vsb.config(command=self.inventory_tree.yview)
        hsb.config(command=self.inventory_tree.xview)
        
        self.inventory_tree.heading("Name", text="Item Name")
        self.inventory_tree.heading("Category", text="Category")
        self.inventory_tree.heading("Quantity", text="Quantity")
        self.inventory_tree.heading("Price", text="Price")
        self.inventory_tree.heading("Total Value", text="Total Value")
        
        self.inventory_tree.column("Name", width=150)
        self.inventory_tree.column("Category", width=100)
        self.inventory_tree.column("Quantity", width=80)
        self.inventory_tree.column("Price", width=80)
        self.inventory_tree.column("Total Value", width=100)
        
        self.inventory_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        self.refresh_inventory_display()
    
    def create_shopping_tab(self):
        """Create the shopping cart tab."""
        shopping_frame = ttk.Frame(self.notebook)
        self.notebook.add(shopping_frame, text="Shopping Cart")
        
        title_label = ttk.Label(shopping_frame, text="Nosh & Nibbles Shopping Cart", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(column=0, row=0, columnspan=3, pady=15)
        
        content = ttk.Frame(shopping_frame, padding=(15, 15, 15, 15))
        content.grid(column=0, row=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        shopping_frame.columnconfigure(0, weight=1)
        shopping_frame.rowconfigure(1, weight=1)
        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=2)
        content.columnconfigure(2, weight=1)
        
        item_label = ttk.Label(content, text="Enter Item:")
        item_label.grid(column=0, row=0, padx=5, pady=5, sticky=tk.W)
        
        self.item_entry = ttk.Entry(content, width=25)
        self.item_entry.grid(column=1, row=0, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        quantity_label = ttk.Label(content, text="Quantity:")
        quantity_label.grid(column=0, row=1, padx=5, pady=5, sticky=tk.W)
        
        self.quantity_entry = ttk.Entry(content, width=25)
        self.quantity_entry.grid(column=1, row=1, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        self.add_button = ttk.Button(content, text="Add to Cart", command=self.add_to_cart)
        self.add_button.grid(column=2, row=0, rowspan=2, padx=5, pady=5, sticky=(tk.N, tk.S, tk.E, tk.W))
        
        separator = ttk.Separator(content, orient='horizontal')
        separator.grid(column=0, row=2, columnspan=3, sticky=(tk.W, tk.E), pady=15)
        
        cart_label = ttk.Label(content, text="Shopping Cart:", font=('Arial', 12, 'bold'))
        cart_label.grid(column=0, row=3, padx=5, pady=5, sticky=tk.W)
        
        listbox_frame = ttk.Frame(content)
        listbox_frame.grid(column=0, row=4, columnspan=3, padx=5, pady=5, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar = ttk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
        
        self.cart_listbox = tk.Listbox(listbox_frame, height=10, yscrollcommand=scrollbar.set, 
                                       font=('Courier', 10))
        scrollbar.config(command=self.cart_listbox.yview)
        
        self.cart_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.clear_button = ttk.Button(content, text="Clear Cart", command=self.clear_cart)
        self.clear_button.grid(column=2, row=3, padx=5, pady=5, sticky=(tk.E, tk.W))
        
        totals_frame = ttk.Frame(content)
        totals_frame.grid(column=0, row=5, columnspan=3, padx=5, pady=10, sticky=(tk.W, tk.E))
        
        self.total_items_label = ttk.Label(totals_frame, text="Total Items: 0", font=('Arial', 11, 'bold'))
        self.total_items_label.pack(side=tk.LEFT, padx=10)
        
        self.total_amount_label = ttk.Label(totals_frame, text="Total Amount: $0.00", 
                                           font=('Arial', 11, 'bold'))
        self.total_amount_label.pack(side=tk.LEFT, padx=10)
        
        self.progress = ttk.Progressbar(content, orient='horizontal', length=200, mode='determinate', maximum=50)
        self.progress.grid(column=0, row=6, columnspan=3, padx=5, pady=10, sticky=(tk.W, tk.E))
        
        self.checkout_button = ttk.Button(content, text="Checkout", command=self.checkout)
        self.checkout_button.grid(column=0, row=7, columnspan=3, pady=15)
        
        content.rowconfigure(4, weight=1)
    
    def refresh_inventory_display(self):
        """Refresh the inventory treeview display."""
        for item in self.inventory_tree.get_children():
            self.inventory_tree.delete(item)
        
        for item in self.inventory.get_all_items():
            self.inventory_tree.insert("", tk.END, values=(
                item.name,
                item.category,
                item.quantity,
                f"${item.price:.2f}",
                f"${item.calculate_total_value():.2f}"
            ))
    
    def add_item_dialog(self):
        """Show dialog to add a new item to inventory."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Item")
        dialog.geometry("400x300")
        
        ttk.Label(dialog, text="Item Name:").grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        name_entry = ttk.Entry(dialog, width=30)
        name_entry.grid(row=0, column=1, padx=10, pady=10)
        
        ttk.Label(dialog, text="Category:").grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        category_entry = ttk.Entry(dialog, width=30)
        category_entry.grid(row=1, column=1, padx=10, pady=10)
        
        ttk.Label(dialog, text="Quantity:").grid(row=2, column=0, padx=10, pady=10, sticky=tk.W)
        quantity_entry = ttk.Entry(dialog, width=30)
        quantity_entry.grid(row=2, column=1, padx=10, pady=10)
        
        ttk.Label(dialog, text="Price:").grid(row=3, column=0, padx=10, pady=10, sticky=tk.W)
        price_entry = ttk.Entry(dialog, width=30)
        price_entry.grid(row=3, column=1, padx=10, pady=10)
        
        def submit():
            try:
                name = name_entry.get().strip()
                category = category_entry.get().strip()
                quantity = int(quantity_entry.get().strip())
                price = float(price_entry.get().strip())
                
                if self.inventory.add_item(name, category, quantity, price):
                    self.refresh_inventory_display()
                    dialog.destroy()
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid input: {e}")
        
        ttk.Button(dialog, text="Add Item", command=submit).grid(row=4, column=0, columnspan=2, pady=20)
    
    def update_item_dialog(self):
        """Show dialog to update an existing item."""
        name = simpledialog.askstring("Update Item", "Enter item name to update:")
        if not name:
            return
        
        item = self.inventory.search_item(name)
        if not item:
            messagebox.showerror("Error", f"'{name}' not found in inventory!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Update {item.name}")
        dialog.geometry("400x300")
        
        ttk.Label(dialog, text="Category:").grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        category_entry = ttk.Entry(dialog, width=30)
        category_entry.insert(0, item.category)
        category_entry.grid(row=0, column=1, padx=10, pady=10)
        
        ttk.Label(dialog, text="Quantity:").grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        quantity_entry = ttk.Entry(dialog, width=30)
        quantity_entry.insert(0, str(item.quantity))
        quantity_entry.grid(row=1, column=1, padx=10, pady=10)
        
        ttk.Label(dialog, text="Price:").grid(row=2, column=0, padx=10, pady=10, sticky=tk.W)
        price_entry = ttk.Entry(dialog, width=30)
        price_entry.insert(0, str(item.price))
        price_entry.grid(row=2, column=1, padx=10, pady=10)
        
        def submit():
            try:
                category = category_entry.get().strip()
                quantity = int(quantity_entry.get().strip())
                price = float(price_entry.get().strip())
                
                if self.inventory.update_item(name, category, quantity, price):
                    messagebox.showinfo("Success", f"'{item.name}' updated successfully!")
                    self.refresh_inventory_display()
                    dialog.destroy()
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid input: {e}")
        
        ttk.Button(dialog, text="Update Item", command=submit).grid(row=3, column=0, columnspan=2, pady=20)
    
    def remove_item_dialog(self):
        """Show dialog to remove an item."""
        name = simpledialog.askstring("Remove Item", "Enter item name to remove:")
        if not name:
            return
        
        item = self.inventory.search_item(name)
        if not item:
            messagebox.showerror("Error", f"'{name}' not found in inventory!")
            return
        
        confirm = messagebox.askyesno("Confirm", f"Are you sure you want to remove '{item.name}'?")
        if confirm:
            if self.inventory.remove_item(name):
                self.refresh_inventory_display()
    
    def search_item_dialog(self):
        """Show dialog to search for an item."""
        name = simpledialog.askstring("Search Item", "Enter item name to search:")
        if not name:
            return
        
        item = self.inventory.search_item(name)
        if item:
            info = f"Item: {item.name}\n"
            info += f"Category: {item.category}\n"
            info += f"Quantity: {item.quantity}\n"
            info += f"Price: ${item.price:.2f}\n"
            info += f"Total Value: ${item.calculate_total_value():.2f}"
            messagebox.showinfo(f"Item Found: {item.name}", info)
        else:
            messagebox.showerror("Not Found", f"'{name}' not found in inventory!")
    
    def add_to_cart(self):
        """Add an item to the shopping cart with smart pricing."""
        item_name = self.item_entry.get().strip()
        quantity_str = self.quantity_entry.get().strip()
        
        if not item_name:
            messagebox.showwarning("Input Error", "Please enter an item name.")
            self.item_entry.focus()
            return
        
        if not quantity_str:
            messagebox.showwarning("Input Error", "Please enter a quantity.")
            self.quantity_entry.focus()
            return
        
        try:
            quantity = int(quantity_str)
            if quantity <= 0:
                messagebox.showwarning("Input Error", "Quantity must be a positive number.")
                self.quantity_entry.focus()
                return
        except ValueError:
            messagebox.showwarning("Input Error", "Quantity must be a valid number.")
            self.quantity_entry.focus()
            return
        
        item_name = item_name.title()
        
        inventory_item = self.inventory.search_item(item_name)
        
        if inventory_item:
            price = inventory_item.price
            
            self.cart_data.append((item_name, quantity, price))
            
            item_total = quantity * price
            cart_entry = f"{item_name:<25} Qty: {quantity:<5} ${item_total:>8.2f}"
            self.cart_listbox.insert(tk.END, cart_entry)
            
            self.item_entry.delete(0, tk.END)
            self.quantity_entry.delete(0, tk.END)
            
            self.update_totals()
            self.item_entry.focus()
        
        else:
            price_str = simpledialog.askstring("Enter Price", 
                                              f"'{item_name}' is not in inventory.\nEnter price for this item:")
            
            if price_str is None:
                return
            
            try:
                price = float(price_str)
                if price < 0:
                    messagebox.showerror("Error", "Price cannot be negative!")
                    return
            except ValueError:
                messagebox.showerror("Error", "Invalid price! Please enter a valid number.")
                return
            
            category_dialog = CategoryDialog(self.root, item_name)
            self.root.wait_window(category_dialog)
            
            if category_dialog.result is None:
                return
            
            category = category_dialog.result
            
            self.inventory.add_item(item_name, category, 50, price, silent=True)
            self.refresh_inventory_display()
            
            self.cart_data.append((item_name, quantity, price))
            
            item_total = quantity * price
            cart_entry = f"{item_name:<25} Qty: {quantity:<5} ${item_total:>8.2f}"
            self.cart_listbox.insert(tk.END, cart_entry)
            
            self.item_entry.delete(0, tk.END)
            self.quantity_entry.delete(0, tk.END)
            
            self.update_totals()
            self.item_entry.focus()
            
            messagebox.showinfo("Success", 
                              f"'{item_name}' has been added to inventory and your cart!")
    
    def clear_cart(self):
        """Clear all items from the shopping cart."""
        if self.cart_listbox.size() == 0:
            messagebox.showinfo("Cart Empty", "The cart is already empty.")
            return
        
        response = messagebox.askyesno("Confirm Clear", "Are you sure you want to clear the cart?")
        if response:
            self.cart_listbox.delete(0, tk.END)
            self.cart_data.clear()
            self.update_totals()
            messagebox.showinfo("Cart Cleared", "Shopping cart has been cleared.")
    
    def update_totals(self):
        """Update the total items count and total amount."""
        total_items = 0
        total_amount = 0.0
        
        for item_name, quantity, price in self.cart_data:
            total_items += quantity
            total_amount += quantity * price
        
        self.total_items_label.config(text=f"Total Items: {total_items}")
        self.total_amount_label.config(text=f"Total Amount: ${total_amount:.2f}")
        self.progress['value'] = min(total_items, 50)
    
    def checkout(self):
        """Process checkout with payment and receipt."""
        if len(self.cart_data) == 0:
            messagebox.showwarning("Empty Cart", "Your cart is empty! Please add items before checkout.")
            return
        
        total_amount = sum(quantity * price for _, quantity, price in self.cart_data)
        
        payment_dialog = PaymentDialog(self.root, total_amount)
        self.root.wait_window(payment_dialog)
        
        if payment_dialog.result is None:
            return
        
        payment_method = payment_dialog.result
        
        receipt_dialog = ReceiptDialog(self.root, self.cart_data, payment_method)
        self.root.wait_window(receipt_dialog)
        
        messagebox.showinfo("Order Complete", 
                          "Order complete, thank you for shopping at Nosh & Nibbles!")
        
        self.cart_listbox.delete(0, tk.END)
        self.cart_data.clear()
        self.update_totals()
        self.item_entry.focus()
    
    def new_order(self):
        """Start a new order by clearing the cart."""
        if len(self.cart_data) > 0:
            response = messagebox.askyesno("New Order", 
                                          "Start a new order? This will clear the current cart.")
            if response:
                self.cart_listbox.delete(0, tk.END)
                self.cart_data.clear()
                self.update_totals()
                self.item_entry.focus()
        else:
            messagebox.showinfo("New Order", "Ready for a new order!")
            self.item_entry.focus()
    
    def exit_application(self):
        """Exit the application with confirmation."""
        response = messagebox.askyesno("Exit", "Are you sure you want to exit?")
        if response:
            self.root.quit()
    
    def show_about(self):
        """Display information about the application."""
        about_text = """Nosh & Nibbles Inventory & Shopping System
Version 2.0

Complete inventory management and checkout system.

Features:
- Full inventory management (Add, Update, Remove, Search)
- Smart shopping cart with automatic pricing
- Automatic inventory updates for new items
- Payment processing (Card/Cash)
- Receipt generation with timestamp

© 2024 Nosh & Nibbles
Owners: Juwon & Desiree"""
        messagebox.showinfo("About", about_text)
    
    def show_instructions(self):
        """Display usage instructions."""
        instructions = """How to Use:

INVENTORY TAB:
- View all inventory items in the table
- Use buttons or menu to add, update, remove, or search items
- Click Refresh to update the display

SHOPPING CART TAB:
- Enter item name and quantity
- If item exists in inventory, price is automatic
- If item is new, you'll be prompted for:
  * Price
  * Category (from pop-up list)
- New items are automatically added to inventory with quantity 50
- View items in cart with individual totals
- See total items and total amount at bottom
- Progress bar shows cart capacity (max 50 items)
- Click Checkout to complete purchase

CHECKOUT PROCESS:
1. Click "Checkout" button
2. Select payment method (Card or Cash)
3. View detailed receipt with:
   - Date and time stamp
   - All items with quantities and prices
   - Subtotal, tax (8%), and total
   - Payment method
4. Receive confirmation message
5. Cart automatically clears for next order

MENUS:
- File → New Order: Clear cart and start fresh
- File → Exit: Close application
- Inventory → Add/Update/Remove/Search items
- Help → About: Application information
- Help → Instructions: This help screen

TIPS:
- Item names are automatically capitalized
- Existing inventory items use stored prices
- New items default to 50 quantity in inventory
- All transactions include 8% sales tax"""
        messagebox.showinfo("Instructions", instructions)


def main():
    """Main function to run the application."""
    root = tk.Tk()
    app = NoshAndNibblesApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()