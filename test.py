# dashboard.py
from flask import Flask, render_template_string
import requests

app = Flask(__name__)

TEMPLATE = """
<!doctype html>
<html>
<head><title>API Dashboard</title></head>
<body>
<h1>API Responses</h1>
{% for r in responses %}
  <div style="border:1px solid #ccc; padding:10px; margin:10px;">
    <h3>{{ r['endpoint'] }}</h3>
    <pre>{{ r['response'] }}</pre>
  </div>
{% endfor %}
</body>
</html>
"""

responses = []

@app.route("/run")
def run_tests():
    global responses
    responses = []  # reset each time

    # Example API calls
    endpoints = ["https://jsonplaceholder.typicode.com/users",
                 "https://jsonplaceholder.typicode.com/posts"]
    for ep in endpoints:
        resp = requests.get(ep)
        responses.append({
            "endpoint": ep,
            "response": resp.json()
        })

    return render_template_string(TEMPLATE, responses=responses)

if __name__ == "__main__":
    app.run(debug=True)
