
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "Telecom Trouble Ticket Platform",
        "version": "1.0.0",
        "status": "Running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/api/tickets")
def tickets():
    return jsonify([
        {
            "ticket_id": "TT1001",
            "issue": "Network connectivity failure",
            "priority": "P1",
            "status": "Open"
        },
        {
            "ticket_id": "TT1002",
            "issue": "Billing discrepancy",
            "priority": "P2",
            "status": "In Progress"
        }
    ])

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

