"""Validators for different data types."""

import re
from typing import Optional


def is_valid_tron_address(address: str) -> bool:
    """
    Validate the provided TRON address.
    
    A valid TRON address must:
    - Start with 'T'
    - Contain exactly 34 characters
    - Use the Base58Check alphabet (excluding 0, O, I, l)
    
    Args:
        address: Address string to verify
        
    Returns:
        True if the address is valid, otherwise False
    """
    if not address or not isinstance(address, str):
        return False
    
    # Remove leading/trailing whitespace and line breaks
    address = address.strip()
    
    # TRON address pattern: T followed by 33 Base58Check characters
    pattern = r'^T[1-9A-HJ-NP-Za-km-z]{33}$'
    
    return bool(re.match(pattern, address))


def validate_tron_address(address: str) -> str:
    """
    Validate the TRON address and return it if valid.
    
    Args:
        address: TRON address to validate
        
    Returns:
        The validated TRON address
        
    Raises:
        ValueError: If the address is invalid
    """
    if not is_valid_tron_address(address):
        raise ValueError(f"Invalid TRON address: {address}")
    
    return address


def format_tron_address(address: str) -> str:
    """
    Nicely format a TRON address for display.
    
    Args:
        address: TRON address
        
    Returns:
        The formatted address string
    """
    if not address:
        return ""
    
    # Show the first 6 and last 4 characters
    if len(address) > 10:
        return f"{address[:6]}...{address[-4:]}"
    
    return address
