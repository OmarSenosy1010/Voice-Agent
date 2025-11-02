from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Simple in-memory schedule store (dummy data)
schedules = [
    {"id": 1, "slot": "10:00 AM", "status": "available"},
    {"id": 2, "slot": "11:00 AM", "status": "available"},
    {"id": 3, "slot": "12:00 PM", "status": "booked"},
    {"id": 4, "slot": "01:00 PM", "status": "available"},
    {"id": 5, "slot": "02:00 PM", "status": "available"},
]

@app.route('/schedules', methods=['GET'])
def get_schedules():
    return jsonify(schedules)

@app.route('/book', methods=['POST'])
def book_slot():
    data = request.get_json() or {}
    slot_id = data.get('id')
    if slot_id is None:
        return jsonify({'message': 'Missing id'}), 400

    for s in schedules:
        if s['id'] == slot_id:
            if s['status'] == 'available':
                s['status'] = 'booked'
                s['booked_at'] = datetime.utcnow().isoformat()
                return jsonify({'message': 'Booking confirmed!', 'slot': s['slot']})
            else:
                return jsonify({'message': 'Slot not available'}), 400

    return jsonify({'message': 'Slot not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)