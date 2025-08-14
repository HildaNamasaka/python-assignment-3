def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        
        discount_amount = price * (discount_percent / 100)
        
        final_price = price - discount_amount
        return final_price
    
    else:
        return price

print("Simple Discount Calculator ")

original_price_input = input("Enter the original price of the item: ")
original_price = float(original_price_input) 

discount_percent_input = input("Enter the discount percentage : ")
discount_percent = float(discount_percent_input) 


final_price_result = calculate_discount(original_price, discount_percent)


print(f"\nYour final price is: ${final_price_result:.2f}")

if discount_percent >= 20:
    print("A discount of 20% or more was applied!")
else:
    print("No discount was applied as it was less than 20%.")
