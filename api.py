from flask import Flask, request, jsonify

app = Flask(__name__)
d={}
# Simple GET API
@app.route('/hello', methods=['GET'])
def hello_world():
    return jsonify({"message": "Hello from Flask API!","data":d['n']})


# Simple POST API
@app.route('/add', methods=['POST'])
def add_numbers():
    data = request.json  # Get JSON data from request body
    num1 = data.get('num1')
    num2 = data.get('num2')
    result = num1 + num2
    d["n"] = num1
    # return jsonify({"result": result})
    html = f"""
    <html>
      <head><title>Result</title></head>
      <body>
        <h1>Sum</h1>
        <p>{num1} + {num2} = <strong>{result}</strong></p>
      </body>
    </html>
    """
    # return html
    return {"num":num1}
if __name__ == '__main__':
    app.run(host='0.0.0.0')



    # waitress-serve --listen=0.0.0.0:5000 api:app   
