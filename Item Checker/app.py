from flask import Flask, jsonify, request

app = Flask(__name__)

DUMMY_DATA = {1:20, 2:0, 3:5, 6:8}

@app.get('/api/whole_item_checker')
def whole_item():

    try:
        data = request.get_json()

    except Exception:
        return jsonify({"status":"error",
                        "message":"invalid JSON format"}), 400

    INVENTORY = {}

    for item in data:

        try:
            assert "id" in item and "quantity" in item

        except Exception:
            return jsonify({"status":"error",
                            "message":"invalid item format (no item 'id' or 'quantity')"}), 400

        if item['id'] < 1 or item['quantity'] < 0:
            return jsonify({"status":"error",
                            "message":"invalid 'id' and 'quantity' format"}), 400

        try:
            
            INVENTORY[item['id']] = DUMMY_DATA[item['id']]
            diff = DUMMY_DATA[item['id']] - item['quantity']
            DUMMY_DATA[item['id']] = max(0, diff)

        except Exception:

            return jsonify({"status":"error",
                            "message":f"there is no item {item['id']}"}), 400
        
    RESULT = {item_id:DUMMY_DATA[item_id] for item_id in DUMMY_DATA if DUMMY_DATA[item_id] == 0}

    for item_id in INVENTORY:
        DUMMY_DATA[item_id] = INVENTORY[item_id]
    
    return jsonify({"status":"success",
                    "message":f"here is the data for items which are out of stock",
                    "result":RESULT}), 200

        

@app.get('/api/item_checker')
def checking_item():

    try:
        data = request.get_json()

    except Exception:
        return jsonify({"status":"error",
                        "message":"invalid JSON format"}), 400
    
    if data['id'] < 1 or data['quantity'] < 0:
        return jsonify({"status":"error",
                        "message":"invalid 'id' and 'quantity' format"}), 400

    try:
        
        remaining_quantity = DUMMY_DATA[data['id']]
        if remaining_quantity >= data['quantity']:

            remains = remaining_quantity - data['quantity']
            return jsonify({"status":"success",
                            "message":f"the quantity of {data['quantity']} requested is acceptable, the quantity of remaining item will be {remains}"}), 200
        
        else:

            lacking = data['quantity'] - remaining_quantity
            return jsonify({"status":"success",
                            "message":f"the quantity of {data['quantity']} requested is not acceptable, it lacks {lacking} items"}), 200
        
    except Exception:
        
        return jsonify({"status":"error",
                        "message":f"there is no item {data['id']}"}), 400
    
if __name__ == "__main__":
    
    app.run(port=5000, debug=True)

@app.post('/api/item_checker')
def checking_item():

    try:
        data = request.get_json()

    except Exception:
        return jsonify({"status":"error",
                        "message":"invalid JSON format"}), 400
    
    if data['id'] < 1 or data['quantity'] < 0:
        return jsonify({"status":"error",
                        "message":"invalid 'id' and 'quantity' format"}), 400

    try:
        
        remaining_quantity = DUMMY_DATA[data['id']]
        if remaining_quantity >= data['quantity']:

            remains = remaining_quantity - data['quantity']
            return jsonify({"status":"success",
                            "message":f"the quantity of {data['quantity']} requested is acceptable, the quantity of remaining item will be {remains}"}), 200
        
        else:

            lacking = data['quantity'] - remaining_quantity
            return jsonify({"status":"success",
                            "message":f"the quantity of {data['quantity']} requested is not acceptable, it lacks {lacking} items"}), 200
        
    except Exception:
        
        return jsonify({"status":"error",
                        "message":f"there is no item {data['id']}"}), 400
    
if __name__ == "__main__":
    
    app.run(port=5000, debug=True)