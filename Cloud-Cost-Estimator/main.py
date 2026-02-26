# 1. Input section
print("---Cloud Server Cost Estimator---")
server_name = input("Put your server name here : ")
hourly_rate_text = input("How much USD per hour : ")
daily_usage_hours_text = input("How long you use the server : ")

# 2. Process section
# Convert string inputs to floats for calculation
hourly_rate_num = float(hourly_rate_text)
daily_usage_hours_num = float(daily_usage_hours_text)
days_in_month = 30

# 3. Calculation section
daily_cost = hourly_rate_num * daily_usage_hours_num
monthly_cost = daily_cost * days_in_month

# 4. Output section
print("\n---Estimated cost report---")
print("Server name : ", server_name)
print("Daily cost is : $", daily_cost)
print(f"Monthly cost is : ${monthly_cost:.2f}")