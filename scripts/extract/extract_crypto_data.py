def main():
    URL = 'https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc'
    response = requests.get(URL)
    response.raise_for_status()

    df = pd.DataFrame(response.json())
    df = df[['name','symbol','current_price','circulating_supply','last_updated']]
    
    df.to_csv(
        r'C:\Users\user\Desktop\python projects\finance_etl\data\raw_csv\crypto_data.csv',
        index=False
    )

if __name__ == "__main__":
    main()
