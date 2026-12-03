
def get_rate_per_kg(destination):
    if destination == "Domestic" :
        rate = 5.00
    elif destination == "International":
        rate = 15.00
        
    else:
        rate = 0.00
    base_cost = weight * rate
    return base_cost

    # TODO: Implement this function
    pass

def get_express_charge(is_express):
    
    """
    Returns 10.0 if is_express is True, otherwise 0.0.
    """
    # TODO: Implement this function
    pass

def calculate_shipping_quote(weight, destination, is_express):
    """
    Calculates final quote: (weight * rate) + express_charge
    """
    # TODO: Implement this function
    pass
