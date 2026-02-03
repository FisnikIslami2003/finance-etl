import pandas as pd

def transform(df):
    df["current_price"]=df["current_price"].round(2)
    df["circulating_supply"]=df["circulating_supply"].round(2)
    df=df.sort_values(by="current_price",ascending=False)
    df=df.drop_duplicates(subset=["symbol"])
    df=df[df["current_price"]>0]
    df=df[df["circulating_supply"]>0]
    df["market_cap"]=df["current_price"]*df["circulating_supply"]

    return df
    
    
   
def main():
    df=pd.read_csv(r'C:\Users\user\Desktop\python projects\finance_etl\data\raw_csv\crypto_data.csv')
    df=transform(df)
    df.to_csv(r"C:\Users\user\Desktop\python projects\finance_etl\data\processed_csv\processed_crypto.csv",index=False)
if __name__ == "__main__":
    main()