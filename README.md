This document explains the calculate_discount function and demonstrates its usage.

Function Definition:
The calculate_discount(price, discount_percent) function takes two arguments:

price: The original price of the item.

discount_percent: The percentage of discount to be applied.

Logic:
The function first checks if the discount_percent is 20 or greater.

If the discount is 20% or higher, it calculates the discounted amount and subtracts it from the original price to get the final price.

If the discount is less than 20%, no discount is applied, and the function simply returns the original price.

Usage:
After defining the function, the program will:

Ask the user to input the original price.

Ask the user to input the discount percentage.

Call the calculate_discount function with these inputs.

Print the final price, indicating whether a discount was applied or not.
