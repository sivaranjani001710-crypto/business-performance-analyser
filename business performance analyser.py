months=["jan","feb","mar","apr","may","jun"]
sales=[]
print("enter sales for 6 months:")
for month in months:
   amount=float(input(f"{month}:"))
   sales.append(amount)
total_sales=sum(sales)
average_sales=total_sales/len(sales)
highest_sale=max(sales)
lowest_sale=min(sales)
highest_month=months[sales.index(highest_sale)]
lowest_month=months[sales.index(lowest_sale)]
print("\n----Business Performance Report----")
print(f"Total Sales:{total_sales}")
print(f"Average Sales:{average_sales:.2f}")
print(f"Highest Sales:{highest_sale}({highest_month})")
print(f"Lowest Sales:{lowest_sale}({lowest_month})")
if average_sales>=50000:
    print("Business Performance:Excellent")
elif average_sales<=25000:
    print("Business Performance:Good")
else:
    print("Business Performance:Needs Improvement")
