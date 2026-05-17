def get_um(connection):
    cursor = connection.cursor()
    query = "SELECT * FROM gs.um"
    cursor.execute(query)   # ✅ query run karni zaruri hai

    response = []
    for (um_id, um_name) in cursor:
        response.append({
            'um_id': um_id,
            'um_name': um_name
        })

    cursor.close()
    return response


if __name__ == '__main__':
    from sql_connection import get_sql_connection

    connection = get_sql_connection()
    print(get_um(connection))
# def get_um(connection):
#     cursor = connection.cursor()
#     query = "SELECT * FROM gs.um"
#     cursor.execute(query)

#     response = []
#     for (um_id, um_name) in cursor:
#         response.append({
#             'um_id': um_id,
#             'um_name': um_name
#         })

#     cursor.close()
#     return response

