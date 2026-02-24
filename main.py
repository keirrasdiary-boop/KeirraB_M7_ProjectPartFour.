import tkinter as tk
from tkinter import ttk, messagebox

class GroceryStoreApp:
    """
    Main application class for Nosh & Nibbles Grocery Store.
    Manages the shopping cart interface and operations.
    """
    
    def __init__(self, root):
        """Initialize the application with the main window."""
        self.root = root
        self.root.title("Nosh & Nibbles - Grocery Store")
        self.root.geometry("600x700")
        
        # Create menu bar
        self.create_menu()
        
        # Create main content frame
        self.create_widgets()
        
        # Configure grid weights for responsiveness
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
    
    def create_menu(self):
        """Create the menu bar with File and Help menus."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New Order", command=self.new_order)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_application)
        menubar.add_cascade(label="File", menu=file_menu)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
        menubar.add_cascade(label="Help", menu=help_menu)
    
    def create_widgets(self):
        """Create all GUI widgets for the application."""
        # Main content frame with padding
        content = ttk.Frame(self.root, padding=(15, 15, 15, 15))
        content.grid(column=0, row=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid columns for responsiveness
        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=2)
        content.columnconfigure(2, weight=1)
        
        # Title Label
        title_label = ttk.Label(content, text="Nosh & Nibbles Grocery Store", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(column=0, row=0, columnspan=3, pady=(0, 15))
        
        # Item Entry Section
        item_label = ttk.Label(content, text="Enter Item:")
        item_label.grid(column=0, row=1, padx=5, pady=5, sticky=tk.W)
        
        self.item_entry = ttk.Entry(content, width=25)
        self.item_entry.grid(column=1, row=1, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        # Quantity Entry Section
        quantity_label = ttk.Label(content, text="Quantity:")
        quantity_label.grid(column=0, row=2, padx=5, pady=5, sticky=tk.W)
        
        self.quantity_entry = ttk.Entry(content, width=25)
        self.quantity_entry.grid(column=1, row=2, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        # Category Radio Buttons Section
        category_label = ttk.Label(content, text="Category:")
        category_label.grid(column=0, row=3, padx=5, pady=5, sticky=tk.W)
        
        self.category_var = tk.StringVar(value="Fruits")
        
        fruits_radio = ttk.Radiobutton(content, text="Fruits", 
                                       variable=self.category_var, value="Fruits")
        fruits_radio.grid(column=1, row=3, padx=5, pady=2, sticky=tk.W)
        
        vegetables_radio = ttk.Radiobutton(content, text="Vegetables", 
                                           variable=self.category_var, value="Vegetables")
        vegetables_radio.grid(column=1, row=4, padx=5, pady=2, sticky=tk.W)
        
        dairy_radio = ttk.Radiobutton(content, text="Dairy", 
                                      variable=self.category_var, value="Dairy")
        dairy_radio.grid(column=1, row=5, padx=5, pady=2, sticky=tk.W)
        
        bakery_radio = ttk.Radiobutton(content, text="Bakery", 
                                       variable=self.category_var, value="Bakery")
        bakery_radio.grid(column=1, row=6, padx=5, pady=2, sticky=tk.W)
        
        # Add to Cart Button
        self.add_button = ttk.Button(content, text="Add to Cart", 
                                     command=self.add_to_cart)
        self.add_button.grid(column=2, row=1, rowspan=2, padx=5, pady=5, 
                            sticky=(tk.N, tk.S, tk.E, tk.W))
        
        # Separator
        separator = ttk.Separator(content, orient='horizontal')
        separator.grid(column=0, row=7, columnspan=3, sticky=(tk.W, tk.E), pady=15)
        
        # Cart Display Section
        cart_label = ttk.Label(content, text="Shopping Cart:", 
                              font=('Arial', 12, 'bold'))
        cart_label.grid(column=0, row=8, padx=5, pady=5, sticky=tk.W)
        
        # Listbox with scrollbar
        listbox_frame = ttk.Frame(content)
        listbox_frame.grid(column=0, row=9, columnspan=3, padx=5, pady=5, 
                          sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar = ttk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
        
        self.cart_listbox = tk.Listbox(listbox_frame, height=10, 
                                       yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.cart_listbox.yview)
        
        self.cart_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Clear Cart Button
        self.clear_button = ttk.Button(content, text="Clear Cart", 
                                       command=self.clear_cart)
        self.clear_button.grid(column=2, row=8, padx=5, pady=5, 
                              sticky=(tk.E, tk.W))
        
        # Total Items Label
        self.total_label = ttk.Label(content, text="Total Items: 0", 
                                     font=('Arial', 11, 'bold'))
        self.total_label.grid(column=0, row=10, columnspan=2, padx=5, pady=10, 
                             sticky=tk.W)
        
        # Progress Bar
        self.progress = ttk.Progressbar(content, orient='horizontal', 
                                       length=200, mode='determinate', maximum=50)
        self.progress.grid(column=2, row=10, padx=5, pady=10, sticky=(tk.W, tk.E))
        
        # Make the listbox frame expandable
        content.rowconfigure(9, weight=1)
    
    def add_to_cart(self):
        """
        Add an item to the shopping cart with validation.
        Handles input validation and updates the cart display.
        """
        item = self.item_entry.get().strip()
        quantity_str = self.quantity_entry.get().strip()
        category = self.category_var.get()
        
        # Input validation
        if not item:
            messagebox.showwarning("Input Error", "Please enter an item name.")
            self.item_entry.focus()
            return
        
        if not quantity_str:
            messagebox.showwarning("Input Error", "Please enter a quantity.")
            self.quantity_entry.focus()
            return
        
        # Validate quantity is a positive integer
        try:
            quantity = int(quantity_str)
            if quantity <= 0:
                messagebox.showwarning("Input Error", 
                                      "Quantity must be a positive number.")
                self.quantity_entry.focus()
                return
        except ValueError:
            messagebox.showwarning("Input Error", 
                                  "Quantity must be a valid number.")
            self.quantity_entry.focus()
            return
        
        # Normalize item name to title case
        item = item.title()
        
        # Add to cart listbox
        cart_entry = f"{quantity} x {item} ({category})"
        self.cart_listbox.insert(tk.END, cart_entry)
        
        # Clear input fields
        self.item_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END)
        
        # Update total and progress bar
        self.update_total()
        
        # Focus back to item entry for quick input
        self.item_entry.focus()
    
    def clear_cart(self):
        """Clear all items from the shopping cart."""
        if self.cart_listbox.size() == 0:
            messagebox.showinfo("Cart Empty", "The cart is already empty.")
            return
        
        # Confirm before clearing
        response = messagebox.askyesno("Confirm Clear", 
                                       "Are you sure you want to clear the cart?")
        if response:
            self.cart_listbox.delete(0, tk.END)
            self.update_total()
            messagebox.showinfo("Cart Cleared", "Shopping cart has been cleared.")
    
    def update_total(self):
        """
        Update the total items count and progress bar.
        Calculates total from all items in the cart.
        """
        total_items = 0
        
        # Calculate total items from cart
        for i in range(self.cart_listbox.size()):
            entry = self.cart_listbox.get(i)
            try:
                # Extract quantity from "X x Item (Category)" format
                quantity = int(entry.split(' x ')[0])
                total_items += quantity
            except (ValueError, IndexError):
                # Skip malformed entries
                continue
        
        # Update label
        self.total_label.config(text=f"Total Items: {total_items}")
        
        # Update progress bar (capped at maximum)
        self.progress['value'] = min(total_items, 50)
    
    def new_order(self):
        """Start a new order by clearing the cart."""
        if self.cart_listbox.size() > 0:
            response = messagebox.askyesno("New Order", 
                                          "Start a new order? This will clear the current cart.")
            if response:
                self.cart_listbox.delete(0, tk.END)
                self.update_total()
                self.item_entry.focus()
        else:
            messagebox.showinfo("New Order", "Ready for a new order!")
            self.item_entry.focus()
    
    def exit_application(self):
        """Exit the application with confirmation."""
        response = messagebox.askyesno("Exit", 
                                       "Are you sure you want to exit?")
        if response:
            self.root.quit()
    
    def show_about(self):
        """Display information about the application."""
        about_text = """Nosh & Nibbles Grocery Store
Version 1.0

Developed for inventory and checkout management.

© 2024 Nosh & Nibbles
Owners: Juwon & Desiree"""
        messagebox.showinfo("About", about_text)
    
    def show_instructions(self):
        """Display usage instructions for the application."""
        instructions = """How to Use:

1. Enter the item name
2. Enter the quantity (must be positive)
3. Select a category
4. Click 'Add to Cart'
5. View items in the cart list
6. Use 'Clear Cart' to remove all items
7. Use File → New Order to start fresh
8. Use File → Exit to close the application

The progress bar shows cart capacity (max 50 items)."""
        messagebox.showinfo("Instructions", instructions)


def main():
    """Main function to run the application."""
    root = tk.Tk()
    app = GroceryStoreApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()