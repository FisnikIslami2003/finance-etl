import requests
import pandas as pd

def main():
    URL = 'https://api.worldbank.org/v2/country/USA/indicator/FP.CPI.TOTL.ZG?format=json'
    response = requests.get(URL)

    if response.status_code != 200:
        print('Failed to connect to API')
        return

    data = response.json()
    records = data[1]

    df = pd.DataFrame(records)
    df = df[['date', 'value']]

    df.to_csv(
        r'C:\Users\user\Desktop\python projects\finance_etl\data\raw_csv\inflation.csv',
        index=False
    )

if __name__ == "__main__":
    main()
