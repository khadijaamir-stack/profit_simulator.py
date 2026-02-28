# Smart Business Profit & Break-Even Simulator

def calculate_break_even(fixed_cost, price_per_unit, variable_cost_per_unit):
    contribution_margin = price_per_unit - variable_cost_per_unit
    if contribution_margin <= 0:
        return None
    return fixed_cost / contribution_margin


def calculate_profit(units_sold, fixed_cost, price_per_unit, variable_cost_per_unit):
    revenue = units_sold * price_per_unit
    total_cost = fixed_cost + (units_sold * variable_cost_per_unit)
    return revenue - total_cost


def simulate_pricing(fixed_cost, variable_cost_per_unit, units_sold):
    print("\n--- Profit Simulation for Different Prices ---")
    best_profit = float('-inf')
    best_price = 0

    for price in range(10, 101, 5):
        profit = calculate_profit(units_sold, fixed_cost, price, variable_cost_per_unit)
        print(f"Price: ${price} | Profit: ${profit:.2f}")

        if profit > best_profit:
            best_profit = profit
            best_price = price

    print("\n Best Price Strategy:")
    print(f"Sell at ${best_price} to earn maximum profit of ${best_profit:.2f}")


# --- User Input Section ---
print(" Business Profit & Break-Even Analyzer\n")

fixed_cost = float(input("Enter Fixed Cost: "))
variable_cost = float(input("Enter Variable Cost per Unit: "))
price = float(input("Enter Current Selling Price per Unit: "))
units = float(input("Enter Expected Units Sold: "))

break_even = calculate_break_even(fixed_cost, price, variable_cost)

if break_even:
    print(f"\n Break-even Point: {break_even:.2f} units")
else:
    print("\n No break-even possible (price too low).")

profit = calculate_profit(units, fixed_cost, price, variable_cost)
print(f" Expected Profit: ${profit:.2f}")

simulate_pricing(fixed_cost, variable_cost, units)
