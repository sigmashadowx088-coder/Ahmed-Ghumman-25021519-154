clients = int(input("Enter number of clients: "))
rate_per_day = 800
total_revenue = 0

for i in range(1, clients + 1):
    days = int(input(f"Enter number of days for client {i}: "))
    bill = days * rate_per_day

    if days > 10:
        discount = bill * 0.10
        bill -= discount

    print(f"Bill for client {i}: Rs {bill}")
    total_revenue += bill

print("Total revenue from all clients: Rs", total_revenue)