import pandas as pd

def load_data(path):
    df = pd.read_excel(path)
    return df

def clean_data(df):
    # Remove missing CustomerID
    df = df.dropna(subset=['CustomerID'])

    # Remove negative or zero quantity
    df = df[df['Quantity'] > 0]

    # Convert date
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # Create Total Price
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

    return df