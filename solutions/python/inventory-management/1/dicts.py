"""Functions to keep track and alter inventory."""


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """
    # Arrange
    # items = ['coal','diamond','iron','coal','diamond','coal']
    # count = 1 #this variable not needed to begin with. Just do the inventory[key] += 1
    inventory = {}
    # Act
    for item in items:
        if item not in inventory:
            inventory[item] = 1
        else:
            inventory[item] += 1
    # inventory = {item:count for count, item in enumerate(items)} #Attempted to write code in single line
    # Assert
    # print(inventory)
    return inventory


def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """
    # # Arrange
    # items = ["wood", "iron", "coal", "wood"] # List of things
    # inventory = {'wood':2,
    #         'coal':12} # Dictionary of inventory
    # Act
    for item in items:
        if item not in inventory:
            inventory[item] = 1
        else:
            inventory[item] += 1
    # Assert
    # print(inventory)
    return inventory


def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """
    # Arrange
    # items = ["wood", "iron", "coal", "wood"]  # List of things
    # inventory = {'wood': 2,
    #                 'coal': 12}  # Dictionary of inventory
    # Act
    for item in items:
        if item in inventory and inventory[item] > 0:
            inventory[item] -= 1
        else:
            pass
    # Assert
    # print(inventory)
    return inventory


def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """
    # Arrange
    # items = ["wood", "iron", "coal", "wood"]  # List of things
    # inventory = {'wood': 2,
    #                 'coal': 12,
    #                 'apple':1}  # Dictionary of inventory
    # Act
    if item in inventory:
        inventory.pop(item)
    # Assert
    # print(inventory)
    return inventory

def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """
    # Arrange
    # inventory = {'wood': 2,
    #                 'coal': 12,
    #                 'apple':1}  # Dictionary of inventory
    inventory_list = []
    # Act
    for item, value in inventory.items():
        if value > 0:
            inventory_list.append((item,value))
    # Assert
    # print(inventory_list)
    return inventory_list
