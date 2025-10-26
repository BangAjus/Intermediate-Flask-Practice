from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/price/<int:base_price>/tax/<int:tax_rate>")
def calculate_price_int(base_price, tax_rate):
    
    try:
        
        base_price = float(base_price)

        if tax_rate == None:
            tax_rate = round(7, 2)

        else:
            tax_rate = float(tax_rate)
        
        tax_amount = round(base_price * (tax_rate / 100), 2)
        total_price = round(base_price + tax_amount, 2)

        return jsonify({'status':'success',
                        'message':'successfully calculated price',
                        'result':{"base_price": round(base_price, 2), 
                                   "tax_rate": round(tax_rate, 2), 
                                   "tax_amount": tax_amount, 
                                   "total_price": total_price}}), 200
    
    except:
        jsonify({'status':'error',
                 'message':'wrong base price or tax rate data type'}), 400
        
@app.route("/price/<int:base_price>/tax/<float:tax_rate>")
def calculate_price_float(base_price, tax_rate):
    
    try:
        
        base_price = float(base_price)

        if tax_rate == None:
            tax_rate = round(7, 2)

        else:
            tax_rate = float(tax_rate)
        
        tax_amount = round(base_price * (tax_rate / 100), 2)
        total_price = round(base_price + tax_amount, 2)

        return jsonify({'status':'success',
                        'message':'successfully calculated price',
                        'result':{"base_price": round(base_price, 2), 
                                   "tax_rate": round(tax_rate, 2), 
                                   "tax_amount": tax_amount, 
                                   "total_price": total_price}}), 200
    
    except:
        jsonify({'status':'error',
                 'message':'wrong base price or tax rate data type'}), 400
        
if __name__ == '__main__':
    app.run(port=3000,
            debug=True)