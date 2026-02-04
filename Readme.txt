Generate the API from ==> https://www.exchangerate-api.com/  
Install Required Python Library     ==> pip install requests




User Input → API Request → JSON Response → Conversion Logic → Output





import requests

# STEP 1: Paste your API key here
API_KEY = "3431553c603082f7375dbca7"

# STEP 2: API URL
url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"

# STEP 3: Request data from API
response = requests.get(url)
data = response.json()

# STEP 4: Check if API worked
if data["result"] != "success":
    print("Error fetching exchange rates")
    exit()

# STEP 5: Get conversion rates
rates = data["conversion_rates"]

# STEP 6: User input
amount = float(input("Enter amount: "))
from_currency = input("From currency (USD, EUR, GBP, INR, NPR): ").upper()
to_currency = input("To currency (USD, EUR, GBP, INR, NPR): ").upper()

# STEP 7: Convert currency
if from_currency in rates and to_currency in rates:
    result = amount * (rates[to_currency] / rates[from_currency])
    print(f"{amount} {from_currency} = {result:.2f} {to_currency}")
else:
    print("Invalid currency code")
"# currency_Converter" 
