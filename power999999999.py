def power_calculator():
    print("=== Welcome to the Loop Power Calculator ===")
    
    try:
        # 1. Take inputs from the user
        base = float(input("Enter the base number: "))
        exponent = int(input("Enter the exponent (n-th power as a positive integer): "))
        
        # Validation for negative exponents to keep the basic loop clean
        if exponent < 0:
            print("❌ This basic loop example requires a positive integer exponent.")
            return

        # 2. Initialize the result tracker
        result = 1
        
        # 3. LOOP: Multiply the base 'n' times
        for i in range(exponent):
            result *= base
            
        # 4. Display the output
        print(f"\n📈 Result: {base} raised to the power of {exponent} is: {result}")
        
    except ValueError:
        print("❌ Invalid input! Please enter a valid number for base and an integer for exponent.")

    print("=========================================")

# Run the program
if __name__ == "__main__":
    power_calculator()
