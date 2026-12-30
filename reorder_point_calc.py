def reorder_point(daily_sales, lead_time_days, safety_stock):
    rop = daily_sales * lead_time_days + safety_stock
    print(f"Recommended Reorder Point: {rop} units")
if __name__ == "__main__":
    reorder_point(18, 7, 40)
