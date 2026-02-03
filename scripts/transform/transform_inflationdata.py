import pandas as pd

def transform(df):
    df["value"]=df["value"].round(2)
    return df
def main():
    df=pd.read_csv(r"C:\Users\user\Desktop\python projects\finance_etl\data\raw_csv\inflation.csv")
    df=transform(df)
    df.to_csv(r"C:\Users\user\Desktop\python projects\finance_etl\data\processed_csv\processed_inflation.csv",index=False)
    



if __name__ == "__main__":
    main()