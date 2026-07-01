from flask import Flask, jsonify

app = Flask(__name__)

# Celestial body distances in km
POSITIONS = {
    'Zem': 420,
    'Slnko': 152000000,
    'Mesiac': 384000,
    'Mars': 67000000
}


@app.route('/pos', methods=['GET'])
def position():
    """Return current positions of Cosmic1 from celestial bodies."""
    return jsonify({
        'status': 'success',
        'positions': {body: f"{distance} km" for body, distance in POSITIONS.items()}
    })


@app.route('/pos/<body>', methods=['GET'])
def get_position(body: str):
    """Get distance to specific celestial body."""
    if body in POSITIONS:
        distance_km = POSITIONS[body]
        return jsonify({
            'body': body,
            'distance_km': distance_km,
            'distance_miles': round(distance_km * 0.621371, 2)
        })
    return jsonify({'error': 'Body not found', 'available': list(POSITIONS.keys())}), 404


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)