from flask import Flask
from prometheus_client import start_http_server, Counter

app = Flask(__name__)

# Define a Prometheus metric
REQUEST_COUNT = Counter('request_count', 'Total HTTP Requests')

@app.before_request
def before_request_func():
    REQUEST_COUNT.inc()  # Increment counter on every request

@app.route('/')
def home():
    return "Hello from Flask app with Prometheus metrics!"

if __name__ == "__main__":
    # Start metrics server on port 8000
    start_http_server(8000)
    app.run(host='0.0.0.0', port=5000)
