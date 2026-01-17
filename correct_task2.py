def count_valid_emails(emails):
    """
    Count the number of valid email addresses in the given list.
    
    A valid email must:
    - Be a non-empty string
    - Contain exactly one "@" symbol
    - Have at least one character before the "@"
    - Have at least one character after the "@"
    - The part after "@" must contain at least one "." (for domain)
    
    Args:
        emails: List of email strings to validate
    
    Returns:
        int: Number of valid email addresses found
    """
    if not emails:
        return 0
    
    count = 0
    
    for email in emails:
        # Skip None or non-string values
        if not isinstance(email, str):
            continue
        
        # Skip empty strings
        if not email.strip():
            continue
        
        # Basic validation: must have exactly one @ and proper structure
        if email.count("@") == 1:
            parts = email.split("@")
            local_part = parts[0]
            domain_part = parts[1]
            
            # Check that both parts exist and domain has a dot
            if local_part and domain_part and "." in domain_part:
                count += 1
    
    return count
