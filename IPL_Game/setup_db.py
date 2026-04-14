import sqlite3

def create_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # 1. Existing Table: The Quiz Questions
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            image_filename TEXT NOT NULL,
            hint TEXT NOT NULL
        )
    ''')

    # 2. NEW Table: To track who opens the link and their high scores
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            high_score INTEGER DEFAULT 0,
            last_played DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # The list of cricketers
    players = [
        ('MS Dhoni', 'dhoni.jpg', 'Captain Cool of CSK'),
        ('Virat Kohli', 'kohli.jpg', 'The King of RCB'),
        ('Rohit Sharma', 'rohit.jpg', 'Hitman from MI'),
        ('Hardik Pandya','hardik.jpg','The Explosive All-Rounder'),
        ('Gautam Gambhir','gambhir.jpg','The mentor who brought their 3rd trophy'),
        ('Suryakumar Yadav', 'sky.jpg', 'Indias own Mr. 360'),
        ('Rashid Khan', 'rashid.jpg', 'The Afghan Spin Wizard'),
        ('Jasprit Bumrah', 'bumrah.jpg', 'The Yorker King of MI'),
        ('Shubman Gill', 'gill.jpg', 'The Prince of Indian Cricket'),
        ('Rishabh Pant', 'pant.jpg', 'The fearless Spiderman of DC'),
        ('Sanju Samson', 'samson.jpg', 'The elegant captain of Rajasthan'),
        ('Shreyas Iyer', 'iyer.jpg', 'The Title-winning Captain of KKR'),
        ('Rajat Patidar', 'patidar.jpg', 'The RCB star known for his 112* in playoffs'),
        ('Ravindra Jadeja', 'jadeja.jpg', 'CSKs legendary Sir Jadeja'),
        ('KL Rahul', 'klrahul.jpg', 'The classy opener and LSG captain'),
    ]

    # Use INSERT OR IGNORE so you don't get duplicates if you run it twice
    cursor.executemany('INSERT OR IGNORE INTO players (name, image_filename, hint) VALUES (?,?,?)', players)
    
    conn.commit()
    conn.close()
    print("Success: database.db updated with Players and Users tables!")

if __name__ == "__main__":
    create_db()