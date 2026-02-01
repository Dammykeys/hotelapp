from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy data for rooms
rooms = [
    {"id": 1, "type": "Single Room", "price": "$50/night", "description": "Perfect for solo travelers."},
    {"id": 2, "type": "Double Room", "price": "$80/night", "description": "Spacious room for two people."},
    {"id": 3, "type": "Luxury Suite", "price": "$150/night", "description": "Top floor view with premium amenities."}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/rooms')
def room_list():
    return render_template('rooms.html', rooms=rooms)

@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        # Get data from the form
        name = request.form.get('name')
        room_id = request.form.get('room_id')
        date = request.form.get('date')
        
        # Find room name
        room_name = next((r['type'] for r in rooms if str(r['id']) == room_id), 'Unknown')
        
        # In a real app, you would save this to a database
        print(f"New Booking: {name} booked room {room_id} for {date}")
        
        return render_template('confirmation.html', name=name, room_name=room_name, date=date)
    
    return render_template('booking.html', rooms=rooms)

if __name__ == '__main__':
    app.run(debug=True)