from flask import Flask, request, jsonify

app = Flask(__name__)

@app.get('/api/aggregate/<string:agg>')
def aggregation(agg):

    data = request.get_json()
    if not data:
        return jsonify({'status':'error',
                        'message':'there is no JSON data'}), 400
    
    if 'items' not in data or type(data['items']) != list:
        return jsonify({'status':'error',
                        'message':'wrong JSON format'}), 400
    
    try:
        
        available_items = [item['category'] for item in data['items']]
        mandatory_items = ['transportation', 'rent', 'service']

        for item in mandatory_items:
            if item not in available_items:
                data['items'].append({'category':item, 'amount':0})

        if agg == 'sum':

            sums = sum([item['amount'] for item in data['items']])
            return jsonify({'status':'success',
                            'message':f'{agg} aggregation success',
                            'total expenditure':sums,
                            'category_totals':{item['category']:item['amount'] for item in data['items']},
                            'count of transactions':len(available_items)}), 200

        elif agg == 'mean':

            total_items = [item['amount'] for item in data['items']]
            means = sum(total_items) / len(total_items)
            means = round(means, 3)

            return jsonify({'status':'success',
                            'message':f'{agg} aggregation success',
                            'average expenditure':means,
                            'category_totals':{item['category']:item['amount'] for item in data['items']},
                            'count of transactions':len(available_items)}), 200
        
        elif agg == 'std':

            total_items = [item['amount'] for item in data['items']]
            means = sum(total_items) / len(total_items)
            means = round(means, 3)

            variance = sum([item - means for item in total_items]) / len(total_items)
            std = variance ** (1/2)

            return jsonify({'status':'success',
                            'message':f'{agg} aggregation success',
                            'standard deviation expenditure':std,
                            'category_totals':{item['category']:item['amount'] for item in data['items']},
                            'count of transactions':len(available_items)}), 200

    except Exception:

        return jsonify({'status':'error',
                        'message':'data format inside data items is not right'}), 400
    
if __name__ == '__main__':
    app.run(port=7000,
            debug=True)