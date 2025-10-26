from flask import Flask, request, jsonify

app = Flask(__name__)

RESOURCE = {'shooting star spear':{'value':200, 'status':'active'}}

@app.get('/api/resource')
def get_resource():

    return jsonify({'status':'success',
                    'message':'here are the resources available',
                    'result':RESOURCE}), 200

@app.put('/api/resource')
def update_resource():

    data = request.get_json()
    if not data:
        return jsonify({'status':'error',
                        'message':'there is no request available'}), 400
    
    if [i for i in data] != ['name', 'value']:
        return jsonify({'status':'error',
                        'message':'wrong JSON format'}), 400
    
    try:

        RESOURCE[data['name']]['value'] = data['value']
        RESOURCE[data['name']]['status'] = 'updated'

        return jsonify({'status':'success',
                        'message':'resource has successfully updated'}), 200

    except Exception:

        return jsonify({'status':'error',
                        'message':'wrong data submitted for resource update'}), 400
    

@app.delete('/api/resource')
def delete_resource():

    data = request.get_json()
    if not data:
        return jsonify({'status':'error',
                        'message':'there is no request available'}), 400
    
    if 'name' not in data:
        return jsonify({'status':'error',
                        'message':'wrong JSON format'}), 400
    
    try:

        RESOURCE[data['name']]['value'] = None
        RESOURCE[data['name']]['status'] = 'deleted'

        return jsonify({'status':'success',
                        'message':'resource has successfully deleted'}), 204

    except Exception:

        return jsonify({'status':'error',
                        'message':'wrong data submitted for resource update'}), 400
    
if __name__ == '__main__':

    app.run(port=4000,
            debug=True)