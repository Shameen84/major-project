from datetime import datetime
from sql_connection import get_sql_connection

def insert_order(connection, order):
    cursor = connection.cursor()

    # Insert main order
    order_query = ("INSERT INTO orders "
                   "(customer_name, total, datetime) "
                   "VALUES (%s, %s, %s)")
    order_data = (order['customer_name'], order['grand_total'], datetime.now())

    cursor.execute(order_query, order_data)
    order_id = cursor.lastrowid

    # Insert order details
    order_detail_query = ("INSERT INTO order_detail "
                          "(order_id, product_id, quantity, total_price) "
                          "VALUES (%s, %s, %s, %s)")

    order_detail_data = []
    for order_detail_record in order['order_detail']:
        order_detail_data.append((
            order_id,
            int(order_detail_record['product_id']),
            float(order_detail_record['quantity']),
            float(order_detail_record['total_price'])
        ))

    cursor.executemany(order_detail_query, order_detail_data)
    connection.commit()
    cursor.close()

    return order_id


def get_order_detail(connection, order_id):
    cursor = connection.cursor()

    query = ("SELECT order_detail.order_id, order_detail.quantity, order_detail.total_price, "
             "product.name, product.price_per_unit "
             "FROM order_detail "
             "LEFT JOIN product ON order_detail.product_id = product.product_id "
             "WHERE order_detail.order_id = %s")

    data = (order_id,)
    cursor.execute(query, data)

    records = []
    for (order_id, quantity, total_price, product_name, price_per_unit) in cursor:
        records.append({
            'order_id': order_id,
            'quantity': quantity,
            'total_price': total_price,
            'product_name': product_name,
            'price_per_unit': price_per_unit
        })

    cursor.close()
    return records


def get_all_orders(connection):
    cursor = connection.cursor()

    query = "SELECT * FROM orders"
    cursor.execute(query)

    response = []
    for (order_id, customer_name, total, dt) in cursor:
        response.append({
            'order_id': order_id,
            'customer_name': customer_name,
            'total': total,
            'datetime': dt,
        })

    cursor.close()

    # Add order details to each order
    for record in response:
        record['order_detail'] = get_order_detail(connection, record['order_id'])

    return response


if __name__ == '__main__':
    connection = get_sql_connection()
    print(get_all_orders(connection))
    # if __name__ == '__main__':
    #  connection = get_sql_connection()
    #  new_order = {
    #     'customer_name': 'Sabir',
    #     'grand_total': 250.00,
    #     'order_detail': [
    #         {'product_id': 1, 'quantity': 2, 'total_price': 100.00},
    #         {'product_id': 2, 'quantity': 3, 'total_price': 150.00}
    #     ]
    # }

    # order_id = insert_order(connection, new_order)
    # print(f"✅ Order inserted successfully with ID: {order_id}")

    # print(get_all_orders(connection))

    # Example insert
    print(insert_order(connection, {
        'customer_name': 'dhaval',
        'grand_total': 500,
        'order_detail': [
            {'product_id': 1, 'quantity': 2, 'total_price': 50},
            {'product_id': 3, 'quantity': 1, 'total_price': 30}
        ]
    }))
