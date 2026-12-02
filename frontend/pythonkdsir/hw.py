
import numpy as np

data = np.genfromtxt("freshflow_sales.csv", delimiter=",", skip_header=1)

id = data[:, 0]
day = data[:, 1]
outlet = data[:, 2]
product = data[:, 3]
category = data[:, 4]
quantity = data[:, 5]
price = data[:, 6]
cost = data[:, 7]
discount = data[:, 8]
stock = data[:, 9]
payment = data[:, 10]
rating = data[:, 11]

print("FRESHFLOW SALES ANALYSIS")
print("Rows and columns:", data.shape)

print("\nMISSING VALUES")
names = ["ID", "day", "outlet", "product", "category", "quantity",
         "price", "cost", "discount", "stock", "payment", "rating"]
for i in range(12):
    print(names[i], np.isnan(data[:, i]).sum())

unique_id, id_count = np.unique(id, return_counts=True)
duplicate_id = np.isin(id, unique_id[id_count > 1])

bad_day = (day < 1) | (day > 30)
bad_outlet = (outlet < 1) | (outlet > 3)
bad_product = (product < 1) | (product > 8)
bad_quantity = quantity <= 0
bad_price = (price <= 0) | np.isnan(price)
bad_cost = (cost < 0) | np.isnan(cost)
bad_discount = (discount < 0) | (discount > 1)
bad_rating = ((rating < 1) | (rating > 5)) & ~np.isnan(rating)

bad_category = (((product <= 4) & (category != 1)) |
                ((product == 5) | (product == 6)) & (category != 2) |
                (product == 7) & (category != 3) |
                (product == 8) & (category != 4))

print("\nDATA QUALITY COUNTS (some rows can have multiple problems)")
print("Duplicate ID rows:", duplicate_id.sum())
print("Bad days:", bad_day.sum())
print("Bad outlets:", bad_outlet.sum())
print("Bad product/category:", bad_category.sum())
print("Bad quantities:", bad_quantity.sum())
print("Missing or bad prices:", bad_price.sum())
print("Missing or bad costs:", bad_cost.sum())
print("Bad discounts:", bad_discount.sum())
print("Bad ratings:", bad_rating.sum())

valid = (~duplicate_id & ~bad_day & ~bad_outlet & ~bad_product & ~bad_category &
         ~bad_quantity & ~bad_price & ~bad_cost & ~bad_discount & ~bad_rating)
print("Valid rows used:", valid.sum(), "out of", len(data))

gross_sales = quantity * price
discount_amount = gross_sales * discount
revenue = gross_sales - discount_amount
goods_cost = quantity * cost
profit = revenue - goods_cost

print("\nTOTALS (valid rows only)")
print("Gross sales: INR", round(gross_sales[valid].sum(), 2))
print("Discounts: INR", round(discount_amount[valid].sum(), 2))
print("Net revenue: INR", round(revenue[valid].sum(), 2))
print("Cost of goods: INR", round(goods_cost[valid].sum(), 2))
print("Gross profit: INR", round(profit[valid].sum(), 2))
print("Gross margin (%):", round(profit[valid].sum() / revenue[valid].sum() * 100, 2))

print("\nOUTLET COMPARISON")
outlet_names = ["Outlet A", "Outlet B", "Outlet C"]
outlet_revenue = []
outlet_profit = []
for code in [1, 2, 3]:
    rows = valid & (outlet == code)
    outlet_revenue.append(revenue[rows].sum())
    outlet_profit.append(profit[rows].sum())
    print(outlet_names[code - 1], "revenue", round(outlet_revenue[-1], 2),
          "profit", round(outlet_profit[-1], 2))
print("Best outlet by revenue:", outlet_names[np.argmax(outlet_revenue)])
print("Best outlet by profit:", outlet_names[np.argmax(outlet_profit)])

product_names = ["Orange Juice", "Mango Juice", "Apple Juice", "Watermelon Juice",
                 "Banana Smoothie", "Mixed Fruit Smoothie", "Lemonade", "Iced Tea"]
product_units = []
product_profit = []
print("\nPRODUCT COMPARISON")
for code in range(1, 9):
    rows = valid & (product == code)
    product_units.append(quantity[rows].sum())
    product_profit.append(profit[rows].sum())
    print(product_names[code - 1], "units", int(product_units[-1]),
          "profit", round(product_profit[-1], 2))
print("Most units sold:", product_names[np.argmax(product_units)])
print("Most gross profit:", product_names[np.argmax(product_profit)])

print("\nREVENUE STATISTICS")
print("Mean:", round(np.mean(revenue[valid]), 2))
print("Median:", round(np.median(revenue[valid]), 2))
print("Standard deviation:", round(np.std(revenue[valid]), 2))
print("25th and 75th percentiles:", np.percentile(revenue[valid], [25, 75]))

daily_revenue = np.zeros(30)
for number in range(1, 31):
    rows = valid & (day == number)
    daily_revenue[number - 1] = revenue[rows].sum()
print("\nDAILY REVENUE")
print("Revenue by day:", np.round(daily_revenue, 2))
print("Biggest day:", np.argmax(daily_revenue) + 1)
print("Smallest day:", np.argmin(daily_revenue) + 1)
print("Daily changes:", np.round(np.diff(daily_revenue), 2))

print("\nDISCOUNT COMPARISON")                                                           
no_discount = valid & (discount == 0)
discounted = valid & (discount > 0) & (discount <= 0.25)
high_discount = valid & (discount > 0.25) & (discount <= 1)
print("No discount profit:", round(profit[no_discount].sum(), 2))
print("Up to 25% discount profit:", round(profit[discounted].sum(), 2))
print("Above 25% discount profit:", round(profit[high_discount].sum(), 2))

print("\nDISCOUNT SCENARIOS (not predictions)")
for new_rate in [0.10, 0.20]:
    new_revenue = (gross_sales[valid] * (1 - new_rate)).sum()
    new_profit = new_revenue - goods_cost[valid].sum()                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
    print(int(new_rate * 100), "% discount: revenue", round(new_revenue, 2),
          "profit", round(new_profit, 2))

print("\nCONCLUSION")
print("Outlet and product results above can help decide what to investigate.")
print("Check invalid rows before using them. Do not guess missing prices or costs.")
print("This covers only 30 days. Gross profit does not include rent or wages.")
print("Discount comparisons do not prove discounts caused sales to change.")

assert data.shape == (5000, 12)
assert len(daily_revenue) == 30
print("Basic checks passed.")
