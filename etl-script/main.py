# # # from extract import extract_data
# # # from transform import transform_orders, transform_customers, transform_order_items
# # # from load import load_to_mysql

# # # def run_pipeline():
# # #     orders, customers, order_items = extract_data()

# # #     orders = transform_orders(orders)
# # #     customers = transform_customers(customers)
# # #     order_items = transform_order_items(order_items)

# # #     load_to_mysql(customers, "customers")
# # #     load_to_mysql(orders, "orders")
# # #     load_to_mysql(order_items, "order_items")

# # # if __name__ == "__main__":
# # #     run_pipeline()

# # # from extract import extract_data_in_chunks
# # # from transform import transform_orders
# # # from load import load_to_mysql

# # # def run_pipeline():
# # #     for chunk in extract_data_in_chunks('../data/olist_orders_dataset.csv'):
# # #         chunk = transform_orders(chunk)
# # #         load_to_mysql(chunk, "orders")

# # # if __name__ == "__main__":
# # #     run_pipeline()



# # import time
# # from extract import extract_data_in_chunks
# # from transform import transform_orders, transform_customers, transform_order_items
# # from load import load_to_mysql

# # # def run_pipeline():
# # #     print("Pipeline started...")

# # #     for chunk in extract_data_in_chunks('../data/olist_orders_dataset.csv'):
# # #         print("Processing new batch...")

# # #         chunk = transform_orders(chunk)
# # #         load_to_mysql(chunk, "orders")

# # #         print("Batch loaded. Waiting for next data...")
# # #         time.sleep(5)  # simulate real-time

# # #     print("Pipeline finished.")

# # # if __name__ == "__main__":
# # #     run_pipeline()


# # import logging
# # from logger import setup_logger

# # setup_logger()

# # def run_pipeline():
# #     logging.info("Pipeline started")

# #     for chunk in extract_data_in_chunks('../data/olist_orders_dataset.csv'):
# #         logging.info("Processing new chunk")

# #         chunk = transform_orders(chunk)
# #         load_to_mysql(chunk, "orders")

# #         logging.info("Chunk loaded successfully")
# #         time.sleep(5)

# #     logging.info("Pipeline completed")

# # if __name__ == "__main__":
# #     run_pipeline()

# from extract import extract_data
# from transform import (
#     transform_customers,
#     transform_orders,
#     transform_order_items
# )
# from load import load_to_mysql


# def run_pipeline():
#     print("Pipeline started...")

#     orders, customers, order_items = extract_data()

#     # Transform
#     customers = transform_customers(customers)
#     orders = transform_orders(orders)
#     order_items = transform_order_items(order_items)

#     # Load in correct order
#     load_to_mysql(customers, "customers")
#     load_to_mysql(orders, "orders")
#     load_to_mysql(order_items, "order_items")

#     print("Pipeline finished.")


# if __name__ == "__main__":
#     run_pipeline()

import time
import logging

from extract import extract_data, extract_data_in_chunks
from transform import (
    transform_customers,
    transform_orders,
    transform_order_items,
)
from load import load_to_mysql

# setup logging
logging.basicConfig(filename='pipeline.log', level=logging.INFO)


def run_pipeline():
    logging.info("Pipeline started")

    # =========================
    # 🟢 STEP 1: LOAD CUSTOMERS (FULL LOAD)
    # =========================
    logging.info("Loading customers (full load)")

    _, customers, _ = extract_data()

    customers = transform_customers(customers)
    load_to_mysql(customers, "customers")

    logging.info("Customers loaded")

    # =========================
    # 🟢 STEP 2: LOAD ORDERS (CHUNKED)
    # =========================
    logging.info("Loading orders (chunked)")

    for chunk in extract_data_in_chunks('../data/olist_orders_dataset.csv', chunk_size=5000):
        logging.info("Processing orders chunk")

        chunk = transform_orders(chunk)
        load_to_mysql(chunk, "orders")

        time.sleep(2)  # simulate real-time

    logging.info("Orders loaded")

    # =========================
    # 🟢 STEP 3: LOAD ORDER_ITEMS (CHUNKED)
    # =========================
    logging.info("Loading order_items (chunked)")

    for chunk in extract_data_in_chunks('../data/olist_order_items_dataset.csv', chunk_size=5000):
        logging.info("Processing order_items chunk")

        chunk = transform_order_items(chunk)
        load_to_mysql(chunk, "order_items")

        time.sleep(2)

    logging.info("Order items loaded")

    logging.info("Pipeline completed")


if __name__ == "__main__":
    run_pipeline()