from flask import Flask, jsonify
from risk_engine import calculate_risk
import json

app = Flask(__name__)

with open("data/sample_tickets.json") as f:
    tickets = json.load(f)

@app.route("/tickets")
def get_tickets():
    for ticket in tickets:
        ticket["risk"] = calculate_risk(ticket)
    return jsonify(tickets)

if __name__ == "__main__":
    app.run(debug=True)