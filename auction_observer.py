# příklad implementace design patternu Observer

from abc import ABC, abstractmethod
from typing import List


# Observer Interface
class Bidder(ABC):
    """Abstract base class for all bidders (observers)."""
    
    @abstractmethod
    def update(self, item_name: str, new_price: float) -> None:
        """Called when the item's price changes."""
        pass


# Subject (Observable)
class AuctionItem:
    """The auction item that bidders observe for price changes."""
    
    def __init__(self, name: str, starting_price: float):
        self._name = name
        self._price = starting_price
        self._bidders: List[Bidder] = []
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def price(self) -> float:
        return self._price
    
    @price.setter
    def price(self, new_price: float) -> None:
        """Set new price and notify all subscribers."""
        self._price = new_price
        self._notify_all()
    
    def subscribe(self, bidder: Bidder) -> None:
        """Add a new bidder to the notification list."""
        if bidder not in self._bidders:
            self._bidders.append(bidder)
            print(f"[System] {bidder} subscribed to '{self._name}'")
    
    def unsubscribe(self, bidder: Bidder) -> None:
        """Remove a bidder from the notification list."""
        if bidder in self._bidders:
            self._bidders.remove(bidder)
            print(f"[System] {bidder} unsubscribed from '{self._name}'")
    
    def _notify_all(self) -> None:
        """Notify all subscribed bidders about the price change."""
        print(f"\n[Auction] '{self._name}' price changed to ${self._price:.2f}")
        print("-" * 50)
        for bidder in self._bidders:
            bidder.update(self._name, self._price)


# Concrete Observers
class ConcreteBidder(Bidder):
    """A concrete implementation of a bidder."""
    
    def __init__(self, name: str):
        self._name = name
    
    def __str__(self) -> str:
        return f"Bidder '{self._name}'"
    
    def update(self, item_name: str, new_price: float) -> None:
        """React to price change notification."""
        print(f" {self._name} received notification: "
              f"'{item_name}' is now ${new_price:.2f}")


# Demo
def main():
    print("=" * 60)
    print("AUCTION SYSTEM - Observer Pattern Demo")
    print("=" * 60)
    
    # Create an auction item
    vintage_watch = AuctionItem("Vintage Rolex Watch", 1000.00)
    
    # Create two bidders (observers)
    alice = ConcreteBidder("Alice")
    bob = ConcreteBidder("Bob")
    
    # Subscribe both bidders to the item
    print("\n--- Subscribing bidders ---")
    vintage_watch.subscribe(alice)
    vintage_watch.subscribe(bob)
    
    # Change price - both bidders should be notified
    print("\n--- First price change ---")
    vintage_watch.price = 1500.00
    
    # Unsubscribe one bidder
    print("\n--- Unsubscribing Alice ---")
    vintage_watch.unsubscribe(alice)
    
    # Change price again - only remaining bidder should be notified
    print("\n--- Second price change ---")
    vintage_watch.price = 2000.00
    
    print("\n" + "=" * 60)
    print("Demo complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
