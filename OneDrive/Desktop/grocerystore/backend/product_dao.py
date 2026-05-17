import mysql.connector
from sql_connection import get_sql_connection

# def get_all_product(connection):
    # --- Connection create karna ---
def get_all_product(connection):


    cnx = get_sql_connection()
    cursor = cnx.cursor()

    query = ("SELECT * FROM gs.product")
    cursor.execute(query)

    response = []
    for (product_id, price_per_unit, name, um_id, um_name) in cursor:
        print(product_id, price_per_unit, name, um_id, um_name)
        response.append({
            'product_id': product_id,
            'price_per_unit': price_per_unit,
            'name': name,
            'um_id': um_id,
            'um_name': um_name
        })

    cnx.close()
    return response

def insert_new_product(connection, product):
    cursor = connection.cursor()
    
    #  spelling correction + query fix
    query = ("INSERT INTO gs. product (name, um_id, price_per_unit, uom_name) VALUES (%s, %s, %s, %s)")

    #  keys correct ki gayi
    data = (
        product['product_name'],
        product['um_name'],        # yah um_id ke jaisa hai
        product['price_per_unit'],
        'each'                     # aap chahein to yahan apna value rakh sakte hain
    )

    cursor.execute(query, data)
    connection.commit()
    return cursor.lastrowid

# delete karne ke liye

# def delete_product(connection, product_id):
#     cursor = connection.cursor()
#     query = "DELETE FROM gs.product WHERE product_id = %s"
#     data = (product_id,)
#     cursor.execute(query, data)
#     connection.commit()
#     cursor.close()
#     print(f" Product with ID {product_id} deleted successfully.")


# # --- Entry point of program ---
if __name__ == "__main__":
    connection = get_sql_connection()
    
#     # 🔹 Yahan likho product_id jo delete karna hai 
#  ye bhi delete ka part h
    # delete_product(connection, 17)
    
    # connection.close()  //delete ke liye
    # add karne ke liye 
    product_id = insert_new_product(connection, {
        'product_name': 'peas',
        'um_name': '1',
        'price_per_unit': '50'
    })
    
    print(" New product inserted successfully with ID:", 16) # add karne ke liye ye line
    connection.close()
