import requests

def convert_currency():
    print("--- MintCoin Currency Converter ---")


    from_curr = input("From Currency (e.g. USD, EUR, INR): ").upper()
    to_curr = input("To Currency (e.g. INR, USD, GBP): ").upper()
    amount = float(input("Enter Amount: "))

    url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_curr}&to={to_curr}"

    try:
        response = requests.get(url)
        data = response.json()

        converted_amount = data['rates'][to_curr]

        print(f"\n{amount} {from_curr} = {converted_amount} {to_curr}")
        print(f"Last Updated: {data['date']}")

    except Exception as e:
        print("Error: Currency code sahi nahi hai ya internet connection check karein.")

if __name__ == "__main__":
    convert_currency()