import pandas as pd

def extract_data():
    orders = pd.read_csv('../data/olist_orders_dataset.csv')
    customers = pd.read_csv('../data/olist_customers_dataset.csv')
    order_items = pd.read_csv('../data/olist_order_items_dataset.csv')

    return orders, customers, order_items   


# def extract_data_in_chunks(file_path, chunk_size=10000):
#     import pandas as pd
#     for chunk in pd.read_csv(file_path, chunksize=chunk_size):
#         yield chunk


# import pandas as pd

def extract_data_in_chunks(file_path, chunk_size=5000):
    try:
        for chunk in pd.read_csv(file_path, chunksize=chunk_size):
            yield chunk
    except Exception as e:
        print(f"Error while extracting: {e}")