import pandas as pd

def transform_orders(df):
    df = df[['order_id', 'customer_id', 'order_status', 'order_purchase_timestamp']]
    
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'], format='%d-%m-%Y %H:%M')
    
    return df

# def transform_orders(df):
#     df = df.dropna().copy()
#     df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'], format='%d-%m-%Y %H:%M')
#     return df

def transform_customers(df):
    df = df[['customer_id', 'customer_city', 'customer_state']]
    return df

def transform_order_items(df):
    df = df[['order_id', 'product_id', 'price', 'freight_value']]
    return df


def add_metrics(order_items):
    order_items['total_price'] = order_items['price'] + order_items['freight_value']
    return order_items