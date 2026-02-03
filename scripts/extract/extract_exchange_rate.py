import requests
import pandas as pd

def main():
    URL = 'https://open.er-api.com/v6/latest/USD'
    response = requests.get(URL)

    if response.status_code != 200:
        print('Failed to fetch data')
        return

    data = response.json()

    df = pd.DataFrame(
        list(data['rates'].items()),
        columns=['Currency', 'Rate']
    )

    df.to_csv(
        r'C:\Users\user\Desktop\python projects\finance_etl\data\raw_csv\exchange_rate.csv',
        index=False
    )

if __name__ == "__main__":
    main()
