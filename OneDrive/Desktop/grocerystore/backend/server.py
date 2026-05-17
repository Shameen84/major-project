from flask import Flask, request , jsonify

from sql_connection import get_sql_connection

import json

import product_dao
import um_dao
# import backend.um_dao as um_dao

app = Flask(__name__)

# Create a database connection once
connection = get_sql_connection()

@app.route('/getProducts', methods=['GET'])
def get_product():
    try:
        products = product_dao.get_all_product(connection)
        response = jsonify(products)
        response.headers.add('Access-Control-Allow-Origin', '*')  # Allow frontend access
        return response
    except Exception as e:
        print("Error while fetching products:", e)
        return jsonify({'error': str(e)}), 500
    

# @app.route('/getUM', methods=['GET'])
# def get_uom():
#     response = um_dao.get_um(connection)
@app.route('/getUM', methods=['GET'])
def get_um():
    try:
        #import um_dao   # make sure um_dao.py is in the same folder
        ums = um_dao.get_um(connection)
        response = jsonify(ums)
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response
    except Exception as e:
        print("Error while fetching UM:", e)
        return jsonify({'error': str(e)}), 500
    

@app.route('/insertProduct', methods=['POST'])
def insert_product():
    try:
        
        request_payload = json.loads(request.form['data'])
        product_id = product_dao.insert_new_product(connection, request_payload)
        response = jsonify({
            'message': 'Product inserted successfully!',
            'product_id': product_id
        })
        return response

    except Exception as e:
        return jsonify({'error': str(e)}), 400
    

@app.route('/deleteProduct', methods=['POST'])
def delete_product():
    try:
        # Form data se product_id lena
        product_id = request.form['product_id']
        response = product_dao.delete_product(connection, product_id)
        return jsonify({
            'message': f'Product with ID {product_id} deleted successfully.',
            'status': 'success'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400
if __name__ == '__main__':
    print("🚀 Starting Python Flask server for grocery store management system...")
    app.run(host='127.0.0.1', port=5000, debug=True)
