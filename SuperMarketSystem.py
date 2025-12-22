from dataclasses import dataclass
from typing import Dict

# Class to represent an item in inventory
@dataclass
class Item:
    name: str
    quantity: int = 0
    price: float = 0.0  # price per unit


class Inventory:
    """
    Responsible ONLY for stock management:
    - store items
    - restock / remove
    - update prices
    - query quantities and values
    """

    # Constructor 
    def __init__(self):
        # Protected (by convention): don't touch directly from outside
        # Tells the developer what items are consist of
        # Just for clarity, could have used Dict[str, Dict[str, Any]] too
        self._items: Dict[str, Item] = {}

    # ---------- Core operations ----------
    def add_item(self, name: str, quantity: int = 1, price: float | None = None) -> None:
        """
        Restock items.
        - If item doesn't exist, it will be created.
        - If price is provided, it updates the stored price (with validation).
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if name not in self._items:
            # Create new item if not exists
            # Uses the left most argument as the key to the dict
            self._items[name] = Item(name=name, quantity=0, price=0.0)

        # Increase quantity
        self._items[name].quantity += quantity

        # Update price if provided
        if price is not None:
            self.update_price(name, price)

    # Remove items from inventory
    def remove_item(self, name: str, quantity: int = 1) -> None:
        """
        Remove items from stock (e.g., damaged/expired).
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        # Check item exists
        # Returns the item or raises KeyError
        item = self._require_item(name)

        if quantity > item.quantity:
            raise ValueError(f"Cannot remove {quantity}. Only {item.quantity} available for '{name}'.")

        # Decrease quantity
        item.quantity -= quantity

    # Update price of an item
    def update_price(self, name: str, price: float) -> None:
        """
        Set/Update unit price for an item.
        """
        if price < 0:
            raise ValueError("Price cannot be negative.")

        if name not in self._items:
            # Create item with 0 qty if someone sets price before stocking
            self._items[name] = Item(name=name, quantity=0, price=0.0)

        self._items[name].price = float(price)

    # ---------- Queries ----------
    # Get quantity of an item and if not found returns 0 using a temporary Item creation for safety
    def get_quantity(self, name: str) -> int:
        return self._items.get(name, Item(name=name)).quantity

    # Get price of an item and if not found returns 0 using a temporary Item creation for safety
    def get_price(self, name: str) -> float:
        return self._items.get(name, Item(name=name)).price

    # Check if enough quantity is available
    def has_enough(self, name: str, quantity: int) -> bool:
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        return self.get_quantity(name) >= quantity

    # Calculate total inventory value
    def total_value(self) -> float:
        """
        Total inventory value = sum(quantity * price) for all items.
        """
        return sum(item.quantity * item.price for item in self._items.values())

    # Listing all items
    def list_items(self) -> list[Item]:
        """
        Returns a COPY list so caller doesn't modify internal objects accidentally.
        """
        return [Item(i.name, i.quantity, i.price) for i in self._items.values()]

    # ---------- Display helpers ----------
    def display(self) -> None:
        print("=== Inventory ===")
        if not self._items:
            print("(empty)")
            return

        # Print the items in sorted order by name (for nicer display)
        for item in sorted(self._items.values(), key=lambda x: x.name.lower()):
            print(f"{item.name:12} | Qty: {item.quantity:4} | Unit Price: ${item.price:.2f} | Value: ${item.quantity * item.price:.2f}")

        print(f"Total inventory value: ${self.total_value():.2f}")

    # ---------- Internal helper ----------
    def _require_item(self, name: str) -> Item:
        if name not in self._items:
            raise KeyError(f"Item '{name}' not found in inventory.")
        return self._items[name]


class SuperMarket:
    """
    Composition (HAS-A):
    SuperMarket has an Inventory.
    Responsible for selling logic / customer interaction,
    not for raw stock structure.
    """

    def __init__(self):
        self.inventory = Inventory()

    def sell_item(self, name: str, quantity: int = 1) -> float:
        """
        Sells quantity of an item:
        - checks availability
        - checks price is set (optional policy: block if price is 0)
        - decreases stock
        - returns total cost
        """
        # Validate input
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        # Check availability and if not enough, raise error of available stock
        if not self.inventory.has_enough(name, quantity):
            available = self.inventory.get_quantity(name)
            raise ValueError(f"Not enough '{name}' in stock. Available: {available}")

        # Check price exists and is positive
        unit_price = self.inventory.get_price(name)
        if unit_price <= 0:
            # policy choice: disallow selling if price not set or zero
            raise ValueError(f"Cannot sell '{name}' because its price is not set (or is 0).")

        # perform stock reduction
        self.inventory.remove_item(name, quantity)

        total = unit_price * quantity
        return total

    # Sell multiple items at once
    def checkout(self, cart: Dict[str, int]) -> float:
        """
        Sell multiple items at once.
        Cart format: {"Apple": 2, "Banana": 5}
        Returns total bill.
        """
        if not cart:
            return 0.0

        # First pass: validate everything (no partial selling)
        for name, qty in cart.items():
            if qty <= 0:
                raise ValueError(f"Invalid quantity for '{name}': {qty}")
            if not self.inventory.has_enough(name, qty):
                raise ValueError(f"Not enough '{name}'. Available: {self.inventory.get_quantity(name)}")
            if self.inventory.get_price(name) <= 0:
                raise ValueError(f"Price for '{name}' is not set (or is 0).")

        # Second pass: perform selling
        total = 0.0
        for name, qty in cart.items():
            total += self.sell_item(name, qty)

        return total


# -------------------------
# Example usage
# -------------------------
if __name__ == "__main__":
    market = SuperMarket()

    # Stock items
    market.inventory.add_item("Apple", 50, price=0.5)
    market.inventory.add_item("Banana", 30, price=0.3)
    market.inventory.add_item("Orange", 20, price=0.4)

    market.inventory.display()

    # Sell single item
    total = market.sell_item("Apple", 10)
    print(f"\nSold 10 Apple(s). Total: ${total:.2f}")

    # Sell multiple items (checkout)
    bill = market.checkout({"Banana": 5, "Orange": 2})
    print(f"\nCheckout bill: ${bill:.2f}\n")

    market.inventory.display()
