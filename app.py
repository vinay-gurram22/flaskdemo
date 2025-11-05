from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask!"

@app.route('/user', methods=['GET'])
def data():
    return "Hello vinay"

@app.route('/users', methods=['GET','POST'])
def user():
    if request.method == 'GET':
        return "Hello vinay"
    elif request.method == 'POST':
        return "Hello Gurram"

if __name__=='__main__':
    app.run(debug=True)
