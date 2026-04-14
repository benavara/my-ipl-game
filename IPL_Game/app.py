from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import sqlite3
import random

app = Flask(__name__)
# This secret key is required for the login session to work
app.secret_key = "ipl_symposium_2026_key"

def get_db_connection():
    # Added timeout to prevent database locking when 15+ people play
    conn = sqlite3.connect('database.db', timeout=30)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username').strip()
        if username:
            session['user'] = username
            # Initialize the session tracking for this user
            session['seen_ids'] = [] 
            
            conn = get_db_connection()
            # Register the user in the database
            conn.execute('INSERT OR IGNORE INTO users (username) VALUES (?)', (username,))
            conn.commit()
            conn.close()
            return redirect(url_for('home'))
    return render_template('login.html')

@app.route('/')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    players = conn.execute('SELECT * FROM players').fetchall()
    total_q = len(players)
    conn.close()
    
    # Ensure seen_ids exists in session
    if 'seen_ids' not in session:
        session['seen_ids'] = []

    # Filter out players that the user has already seen
    available = [p for p in players if p['id'] not in session['seen_ids']]
    
    if not available:
        return render_template('index.html', finished=True, total=total_q, user=session.get('user'))

    player = random.choice(available)
    
    # CRITICAL: Mark this player as "seen" immediately when the page loads
    # This prevents the same player appearing twice if they refresh
    session['seen_ids'].append(player['id'])
    session.modified = True 
    
    return render_template('index.html', player=player, total=total_q, user=session.get('user'), finished=False)

@app.route('/check', methods=['POST'])
def check():
    data = request.json
    user_guess = data.get('guess', '').lower().strip()
    actual_name = data.get('actual', '').lower().strip()

    # Simple logic: if the guess is part of the name
    if user_guess in actual_name and len(user_guess) > 3:
        return jsonify({"status": "correct", "msg": f"🎉 Correct! It's {data.get('actual')}!"})
    return jsonify({"status": "wrong", "msg": "❌ Wrong! Skipping to next..."})

@app.route('/update_score', methods=['POST'])
def update_score():
    if 'user' in session:
        new_score = request.json.get('score')
        conn = get_db_connection()
        # Updates database if the new score is higher
        conn.execute('UPDATE users SET high_score = ? WHERE username = ? AND high_score < ?', 
                     (new_score, session['user'], new_score))
        conn.commit()
        conn.close()
        return jsonify({"status": "success"})
    return jsonify({"status": "error"}), 403

@app.route('/admin_panel')
def admin_panel():
    conn = get_db_connection()
    # Pulls all users sorted by high score for your leaderboard
    all_users = conn.execute('SELECT * FROM users ORDER BY high_score DESC').fetchall()
    conn.close()
    return jsonify([dict(row) for row in all_users])

@app.route('/reset_session')
def reset_session():
    # Clears history so user can play again
    session['seen_ids'] = []
    session.modified = True
    return jsonify({"status": "success"})

if __name__ == '__main__':
    # threaded=True allows 15+ people to connect at once
    app.run(host='0.0.0.0', port=5000, debug=True, threaded=True)