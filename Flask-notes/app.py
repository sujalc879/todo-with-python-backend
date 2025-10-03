from flask import Flask
from flask_cors import CORS
from routes.notes import notes_bp
from database import init_db

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})  # enable CORS for all routes

init_db()  # initialize DB at startup
app.register_blueprint(notes_bp)

@app.route("/")
def home():
    return {"message": "Welcome to the Flask Notes API with SQLite!"}

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)
