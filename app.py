from flask import Flask, request, jsonify

app = Flask(__name__)

# Step 1: Given data
rooms = [
    {"id": 1, "type": "Single", "price": 1000, "available": True},
    {"id": 2, "type": "Double", "price": 2000, "available": True},
    {"id": 3, "type": "Deluxe", "price": 3000, "available": False},
    {"id": 4, "type": "Suite", "price": 5000, "available": True}
]

bookings = []

# Step 2: Display all rooms
@app.route('/rooms', methods=['GET'])
def get_rooms():
    return jsonify(rooms)

# Step 3: Display available rooms
@app.route('/available-rooms', methods=['GET'])
def available_rooms():
    available = [room for room in rooms if room['available']]
    return jsonify(available)

# Step 4: Display a particular room
@app.route('/rooms/<int:room_id>', methods=['GET'])
def get_room(room_id):
    for room in rooms:
        if room['id'] == room_id:
            return jsonify(room)

    return jsonify({"message": "Room not found"}), 404

# Step 5: Add a new room
@app.route('/rooms', methods=['POST'])
def add_room():
    data = request.get_json()

    new_room = {
        "id": data['id'],
        "type": data['type'],
        "price": data['price'],
        "available": True
    }

    rooms.append(new_room)

    return jsonify({
        "message": "Room added successfully",
        "room": new_room
    }), 201

# Step 6: Book a room
@app.route('/book/<int:room_id>', methods=['POST'])
def book_room(room_id):
    data = request.get_json()

    for room in rooms:
        if room['id'] == room_id:

            if room['available']:
                room['available'] = False

                booking = {
                    "room_id": room_id,
                    "customer": data['customer']
                }

                bookings.append(booking)

                return jsonify({
                    "message": "Room booked successfully",
                    "booking": booking
                }), 201

            return jsonify({"message": "Room is not available"}), 400

    return jsonify({"message": "Room not found"}), 404

# Step 7: View all bookings
@app.route('/bookings', methods=['GET'])
def get_bookings():
    return jsonify(bookings)

# Step 8: Cancel a booking
@app.route('/bookings/<int:room_id>', methods=['DELETE'])
def cancel_booking(room_id):
    for booking in bookings:
        if booking['room_id'] == room_id:
            bookings.remove(booking)

            for room in rooms:
                if room['id'] == room_id:
                    room['available'] = True

            return jsonify({"message": "Booking cancelled successfully"})

    return jsonify({"message": "Booking not found"}), 404

# Step 9: Update room price
@app.route('/rooms/<int:room_id>', methods=['PUT'])
def update_room(room_id):
    data = request.get_json()

    for room in rooms:
        if room['id'] == room_id:
            room['price'] = data['price']

            return jsonify({
                "message": "Room price updated successfully",
                "room": room
            })

    return jsonify({"message": "Room not found"}), 404

# Step 10: Run application
if __name__ == '__main__':
    app.run(debug=True)



