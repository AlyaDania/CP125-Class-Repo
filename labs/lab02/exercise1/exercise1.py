# Lab 02 Exercise 1: Mall Parking

def time_to_minutes (hour,minute):
    total_minutes = hour + minute
    return total_minutes

def calculate_parking_fee (minute):
    if minute <= 15:
        fee = 0
    elif minute <= 60:
        fee = 3
    else:
        extra_minutes = minute - 60
        extra_hours = CEIL(extra_minutes * 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
    return fee
print (calculate_parking_fee)