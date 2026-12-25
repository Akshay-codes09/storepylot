def daily_charge(morning_litres, evening_litres, price_per_litre):
    charge = (morning_litres + evening_litres) * price_per_litre
    return charge


print(daily_charge(0.5, 1, 65))   
print(daily_charge(2, 0, 60))    
print(daily_charge(0, 0, 60))     

def total_charge(days, price):
    total = 0
    for morning, evening in days:
        charge = daily_charge(morning, evening, price)
        total = total + charge
    return total
days = [(1, 0), (1, 0), (0, 0), (2, 0)]
price = 60
print(total_charge(days, price))
customer = {
    "name": "Rahul",
    "price": 60,
    "morning": 1,
    "evening": 0
}