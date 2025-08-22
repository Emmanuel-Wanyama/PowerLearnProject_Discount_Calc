def calculate_discount(price, discount_percent):
    
    if discount_percent >= 20:
        final_price = price * (1 - discount_percent / 100)
        return final_price
    else:
        return price
    
price_input = float(input("Enter the price: "))
discount_input = float(input("Enter the discount percent: "))

    
final_price_result = calculate_discount(price_input, discount_input)
    
print(final_price_result)  # Expected output: 75.0