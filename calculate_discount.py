# 1. Create the function
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price

# 2. Use the function with user input
try:
    # Prompt the user for input
    price = float(input("Enter the original price: "))
    discount = float(input("Enter the discount percentage: "))

    # Call the function
    final_price = calculate_discount(price, discount)

    # Print the result
    if final_price < price:
        print(f"Final price after {discount}% discount: ${final_price:.2f}")
    else:
        print(f"No discount applied. Final price: ${final_price:.2f}")

except ValueError:
    print("Please enter valid numbers for price and discount.")
