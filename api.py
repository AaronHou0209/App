from flask import Flask, request, jsonify 


app = Flask(__name__)


@app.route("/")
def home():
    return Home

@app.route("/get-user/<user_id>")
def get_user(user_id):
    user_date = {
        "user_id" : user_id, 
        "name" : "John Doe",
        "email" : "john@example.com"
    }
    
    extra = request.args.get("extra")
    if extra:
        user_date["extra"] = extra
        
    return jsonify(user_date), 200 

@app.route("/create-user", method ={"POST"})
def create_user():
    if request.method == "POST":
        data = request.get_json()
        
        return jsonify(data), 201 


if __name__ == "__main__":
    app.run(debug = True )