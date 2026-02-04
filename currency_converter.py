import tkinter as tk
from tkinter import ttk, messagebox
import requests

# ---------------- API SETUP ----------------
API_KEY = "3431553c603082f7375dbca7"
URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"

response = requests.get(URL)
data = response.json()

if data["result"] != "success":
    messagebox.showerror("Error", "Failed to fetch exchange rates")
    exit()

rates = data["conversion_rates"]

# ---------------- CURRENCY NAMES ----------------
currency_names = {
    "USD": "United States Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "INR": "Indian Rupee",
    "NPR": "Nepalese Rupee",
    "JPY": "Japanese Yen",
    "AUD": "Australian Dollar",
    "CAD": "Canadian Dollar",
    "CNY": "Chinese Yuan",
    "AED": "UAE Dirham",
    "SAR": "Saudi Riyal",
    "BDT": "Bangladeshi Taka",
    "PKR": "Pakistani Rupee",
    "LKR": "Sri Lankan Rupee",
    "ZAR": "South African Rand"
}

# ---------------- MERGE API + NAMES ----------------
currency_display = []
currency_map = {}

for code in rates:
    name = currency_names.get(code, "Unknown Currency")
    display_text = f"{code} - {name}"
    currency_display.append(display_text)
    currency_map[display_text] = code

currency_display.sort()

# ---------------- CONVERSION FUNCTION ----------------
def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_code = currency_map[from_currency.get()]
        to_code = currency_map[to_currency.get()]

        result = amount * (rates[to_code] / rates[from_code])
        result_label.config(
            text=f"{amount} {from_code} = {result:.2f} {to_code}"
        )
    except:
        messagebox.showerror("Error", "Please enter valid inputs")

# ---------------- GUI WINDOW ----------------
root = tk.Tk()
root.title("Currency Converter - World Currencies")
root.geometry("480x350")
root.resizable(False, False)

# ---------------- GUI ELEMENTS ----------------
tk.Label(root, text="Currency Converter", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Enter Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="From Currency").pack()
from_currency = ttk.Combobox(root, values=currency_display, width=40)
from_currency.pack()
from_currency.set("USD - United States Dollar")

tk.Label(root, text="To Currency").pack()
to_currency = ttk.Combobox(root, values=currency_display, width=40)
to_currency.pack()
to_currency.set("EUR - Euro")

tk.Button(root, text="Convert", command=convert_currency).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack()

# ---------------- RUN APP ----------------
root.mainloop()
