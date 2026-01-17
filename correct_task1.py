def calculate_average_order_value(orders):
    """
    Calculate the average order value for non-cancelled orders.
    
    Args:
        orders: List of order dictionaries, each containing "status" and "amount" keys.
    
    Returns:
        float: Average order value for non-cancelled orders, or 0.0 if no valid orders.
    
    Raises:
        ZeroDivisionError: If orders list is empty or all orders are cancelled.
        KeyError: If an order dictionary is missing required keys.
        TypeError: If amount is not numeric.
    """
    if not orders:
        return 0.0
    
    total = 0
    valid_count = 0
    
    for order in orders:
        if order["status"] != "cancelled":
            total += order["amount"]
            valid_count += 1
    
    if valid_count == 0:
        return 0.0
    
    return total / valid_count
