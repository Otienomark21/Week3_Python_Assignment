def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.

    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage.

    Returns:
        float: The final price after applying the discount, or the original
               price if the discount is less than 20%.
    """
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = price * (discount_percent / 100)
        # Calculate the final price
        final_price = price - discount_amount
        return final_price
    else:
        # If discount is less than 20%, return the original price
        return price

# --- Main program to get user input and use the function ---

if __name__ == "__main__":
    try:
        # Prompt user for original price
        original_price_input = input("Enter the original price of the item: ")
        original_price = float(original_price_input)

        # Prompt user for discount percentage
        discount_percent_input = input("Enter the discount percentage (e.g., 15 for 15%): ")
        discount_percent = float(discount_percent_input)

        # Call the function to calculate the final price
        final_price = calculate_discount(original_price, discount_percent)

        # Print the result
        if discount_percent >= 20:
            print(f"A discount of {discount_percent}% was applied.")
            print(f"The final price after discount is: ${final_price:.2f}")
        else:
            print(f"No discount was applied as the discount percentage was less than 20%.")
            print(f"The original price is: ${final_price:.2f}")

    except ValueError:
        print("Invalid input. Please enter valid numbers for price and discount percentage.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
