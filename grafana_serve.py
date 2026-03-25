from flask import Flask, send_file
import os

app = Flask(__name__)

FILE_PATH = "seizure_data.csv"

@app.route('/data')
def serve_data():
    if os.path.exists(FILE_PATH):
        return send_file(FILE_PATH, mimetype='text/plain')
    else:
        return f"Error: File not found at {FILE_PATH}", 404

@app.route('/seizure_data.csv')
def serve_csv():
    if os.path.exists(FILE_PATH):
        return send_file(FILE_PATH, mimetype='text/plain')
    else:
        return f"Error: File not found at {FILE_PATH}", 404

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
