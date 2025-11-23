print("Welcome to my python program")
def get_sales():
    while True:
        sales_str = input("How many sales did you make today?")
        try:
            sales = float(sales_str)
            if sales < 0:
                print("Please enter a valid number")
                continue
            return sales
        except ValueError:
            print("Please enter a valid number")

sales = get_sales()
weekly_sales = sales * 7
print(f"At this rate you will make {weekly_sales} sales this week")