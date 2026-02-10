from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to st12 CI/CD Lab!"

@app.route('/add')
def add():
    a = request.args.get('a', type=int, default=0)
    b = request.args.get('b', type=int, default=0)
    result = a + b
    return jsonify({'a': a, 'b': b, 'sum': result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

