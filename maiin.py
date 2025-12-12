def calculate_bill(units):
    # --- CONFIGURATION (Based on typical UP/State Rates) ---
    fixed_charge = 110.00  # Base charge per month
    tax_rate = 0.05        # 5% Electricity Duty

    bill_amount = 0.0
    
    # --- SLAB LOGIC ---
    if units <= 100:
        # First 100 units are cheap
        bill_amount = units * 4.50
        
    elif units <= 300:
        # First 100 @ 4.50 + Remaining @ 6.50
        first_slab_cost = 100 * 4.50
        remaining_units = units - 100
        bill_amount = first_slab_cost + (remaining_units * 6.50)
        
    else:
        # First 100 @ 4.50 + Next 200 @ 6.50 + Remaining @ 8.00
        first_slab_cost = 100 * 4.50
        second_slab_cost = 200 * 6.50
        remaining_units = units - 300
        bill_amount = first_slab_cost + second_slab_cost + (remaining_units * 8.00)

    # --- FINAL CALCULATIONS ---
    total_energy_charge = bill_amount + fixed_charge
    electricity_duty = total_energy_charge * tax_rate
    final_bill = total_energy_charge + electricity_duty
    
    return final_bill

# --- MAIN PROGRAM ---
print("\n--- ELECTRICITY BILL CALCULATOR ---")
try:
    # This input command waits for you to type in the terminal
    user_input = float(input("Enter total units consumed (kWh): "))
    
    if user_input < 0:
        print("Units cannot be negative.")
    else:
        total = calculate_bill(user_input)
        print(f"Total Bill Amount: ₹{total:.2f}")
        
except ValueError:
    print("Invalid input! Please enter a number.")