# Weekly Electricity Consumption Matrix

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]

def main():
    appliances = []
    weekly_limits = []
    consumption_matrix = []

    n = int(input("Enter number of appliances: "))

    # Input appliance names and weekly limits
    for i in range(n):
        name = input(f"\nEnter appliance {i + 1} name: ")
        limit = float(input(f"Enter weekly limit for {name} (units): "))
        appliances.append(name)
        weekly_limits.append(limit)

    daily_limit = float(input("\nEnter daily total consumption limit (units): "))

    # Input consumption for 7 days
    for i in range(n):
        print(f"\nEnter daily readings for {appliances[i]}:")
        readings = []

        for day in DAYS:
            value = float(input(f"{day}: "))
            readings.append(value)

        consumption_matrix.append(readings)

    # Appliance-wise weekly totals
    appliance_totals = []

    for i in range(n):
        total = sum(consumption_matrix[i])
        appliance_totals.append(total)

    # Daily totals
    daily_totals = []

    for j in range(7):
        total = 0

        for i in range(n):
            total += consumption_matrix[i][j]

        daily_totals.append(total)

    # Overall total
    weekly_total = sum(appliance_totals)

    # Display report
    print("\n========== WEEKLY ELECTRICITY REPORT ==========")

    print("\nAppliance-wise Consumption:")
    for i in range(n):
        print(f"{appliances[i]}: {appliance_totals[i]:.2f} units")

        if appliance_totals[i] > weekly_limits[i]:
            print("  WARNING: Weekly limit exceeded!")
        else:
            print("  Within weekly limit.")

    print("\nDaily Consumption:")
    for j in range(7):
        print(f"{DAYS[j]}: {daily_totals[j]:.2f} units")

        if daily_totals[j] > daily_limit:
            print("  WARNING: Daily limit exceeded!")

    print(f"\nTotal weekly consumption: {weekly_total:.2f} units")
    print("============================================")


if __name__ == "__main__":
    main()
