from flask import Flask, request, jsonify
from random import choices
from string import ascii_letters, digits
from functools import wraps

app = Flask(__name__)

DUMMY_DATA = {'admin':'1234superadmin',
              'regular':'l1_regularization'}

TOKEN_DATA = {}

@app.post('/api/login')
def login():

    try:
        data = request.get_json()

    except Exception:
        return jsonify({'status':'error',
                        'message':'wrong JSON format!'}), 400
    
    if 'username' not in data and 'password' not in data:
        return jsonify({'status':'error',
                        'message':'there is no username and password'}), 400
    
    username, password = str(data['username']), str(data['password'])

    try:

        if DUMMY_DATA[username] == password:
            token = "".join(choices(ascii_letters + digits, k=20))
            TOKEN_DATA[token] = username

            return {'status':'success',
                    'message':'successfully logged in, here is the token',
                    'result':{'token':token}}, 200
        
        else:
            return {'status':'error',
                    'message':'wrong password'}, 401
        
    except Exception:

        return {'status':'error',
                'message':'username not found'}, 401

def token_required(f):

    @wraps(f)
    def decorated(*args, **kwargs):

        auth_header = request.headers.get('Authorization')

        if not auth_header:
            return jsonify({'status':'error',
                            'message':'authorization required, but missing auth header'}), 401
        
        try:

            header, token = auth_header.split(" ")[0], auth_header.split(" ")[1]
            if header == 'Bearer':

                if token in TOKEN_DATA:
                    return f(*args, **kwargs)
                
                else:
                    return jsonify({'status':'error',
                                    'message':'invalid bearer token'}), 401
                
            else:
                return jsonify({'status':'error',
                                'message':'invalid authorization scheme, expected -Bearer-'}), 401
            
        except IndexError:

            return jsonify({'status':'error',
                            'message':'token header has the wrong from, expected -Bearer <token>-'}), 401
        
    return decorated
        

@app.get('/api/data')
@token_required
def get_data():

    return jsonify({"status": "success",
                    "message": "this is highly confidential data, access granted"}), 200

if __name__ == '__main__':
    app.run(port=2000,
            debug=True)