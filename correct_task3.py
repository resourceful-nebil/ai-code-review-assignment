def average_valid_measurements(values):
    """
    Calculate the average of valid (non-None) measurements.
    
    Only non-None values that can be converted to float are included in the calculation.
    Invalid values (that can't be converted to float) are silently skipped.
    
    Args:
        values: List of measurement values (can include None, numbers, or numeric strings)
    
    Returns:
        float: Average of valid measurements, or 0.0 if no valid measurements found
    """
    if not values:
        return 0.0
    
    total = 0.0
    valid_count = 0
    
    for v in values:
        if v is not None:
            try:
                total += float(v)
                valid_count += 1
            except (ValueError, TypeError):
                # Skip values that can't be converted to float
                continue
    
    if valid_count == 0:
        return 0.0
    
    return total / valid_count
