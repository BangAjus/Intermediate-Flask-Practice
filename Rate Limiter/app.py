from flask import Flask, request, jsonify

BEARER_TOKEN = 'hofewjiognioe0h'
RATE_LIMITS = {'amish':10, 'negan':1}

app = Flask(__name__)

@app.get("/api/status_check")
def check_status():

    data = request.get_json()
    auth_header = request.headers.get('Authorization')

    if not data:
        return jsonify({'status':'error',
                            'message':'there is no JSON requests'}), 400

    if not auth_header or auth_header.split(" ")[0] != 'Bearer':
        return jsonify({'status': 'error',
                        'message':'authorization needed, expected bearer token with format: -Bearer- <token>'}), 401

    try:

        token = auth_header.split(" ")[1]
        if token != BEARER_TOKEN:
            return jsonify({'status':'error',
                            'message':'token invalid'}), 401

        if 'username' not in data:
            return jsonify({'status':'error',
                            'message':'there is no username in JSON, wrong format'}), 400
        
        if RATE_LIMITS[data['username']] > 0:
            RATE_LIMITS[data['username']] -= 1
            return jsonify({'status':'success',
                            'message':f'successful requests from user {data['username']}',
                            'remaining_requests':RATE_LIMITS[data['username']]}), 200
        
        elif RATE_LIMITS[data['username']] == 0:
            return jsonify({'status':'error',
                            'message':f'Rate limit exceeded from user {data['username']}'}), 429
        
    except Exception:

        return jsonify({'status': 'error',
                        'message':'there is no such username'}), 400
    
if __name__ == '__main__':
    app.run(port=6000,
            debug=True)