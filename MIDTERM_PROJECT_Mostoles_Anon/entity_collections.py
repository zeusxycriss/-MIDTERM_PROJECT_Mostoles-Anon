"""
Academic Management System - Collection Wrapper Classes
Provides safe array operations with operator overloading
"""

from typing import Any, List, Optional


class EntityCollection:
    """
    Wrapper around list with operator overloading
    Provides encapsulation and safe access to internal list
    """
    
    def __init__(self, name: str = "Collection"):
        """
        Initialize an EntityCollection
        
        Args:
            name: Name of this collection
        """
        self.name = name
        self._items: List[Any] = []
    
    def add(self, item: Any) -> None:
        """Add an item to the collection"""
        self._items.append(item)
    
    def remove(self, item: Any) -> bool:
        """
        Remove an item from the collection
        
        Returns:
            True if item was removed, False otherwise
        """
        if item in self._items:
            self._items.remove(item)
            return True
        return False
    
    def get_all(self) -> List[Any]:
        """
        Get all items (returns a copy for encapsulation)
        This prevents external code from modifying the internal list
        
        Returns:
            Copy of internal list
        """
        return self._items.copy()
    
    def clear(self) -> None:
        """Clear all items from collection"""
        self._items.clear()
    
    def find_by_id(self, item_id: str, id_attr: str = 'person_id') -> Optional[Any]:
        """
        Find an item by its ID attribute
        Uses case-insensitive search
        
        Args:
            item_id: ID to search for
            id_attr: Name of the ID attribute (e.g., 'person_id', 'course_code')
            
        Returns:
            Found item or None if not found
        """
        # Convert search ID to uppercase for case-insensitive comparison
        search_id = str(item_id).strip().upper()
        
        # Loop through all items
        for item in self._items:
            # Check if item has the attribute
            if hasattr(item, id_attr):
                # Get the value of the attribute
                item_id_value = getattr(item, id_attr)
                # Convert to string, strip whitespace, and uppercase for comparison
                item_id_str = str(item_id_value).strip().upper()
                # Compare with search ID
                if item_id_str == search_id:
                    return item
        # Not found
        return None
    
    def __len__(self) -> int:
        """
        Operator overload: Return number of items
        Allows: len(collection)
        """
        return len(self._items)
    
    def __contains__(self, item: Any) -> bool:
        """
        Operator overload: Check if item exists in collection
        Allows: item in collection
        """
        return item in self._items
    
    def __getitem__(self, index: int) -> Any:
        """
        Operator overload: Get item by index
        Allows: collection[0]
        """
        return self._items[index]
    
    def __add__(self, other):
        """
        Operator overload: Combine two collections
        Allows: collection1 + collection2
        
        Returns:
            New collection with items from both
        """
        # Check if other is also an EntityCollection
        if isinstance(other, EntityCollection):
            # Create new collection with combined name
            combined_name = self.name + "+" + other.name
            new_collection = EntityCollection(combined_name)
            
            # Copy items from first collection
            new_collection._items = self._items.copy()
            
            # Add items from second collection
            for item in other._items:
                new_collection._items.append(item)
            
            return new_collection
        
        # Cannot add with non-EntityCollection
        return NotImplemented
    
    def __str__(self) -> str:
        """
        String representation of collection
        Shows name and count
        """
        count = len(self._items)
        return self.name + " (Count: " + str(count) + ")"