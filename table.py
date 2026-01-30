import sqlite3

# This will create 'agriculture.db' in your current folder
db = sqlite3.connect('agriculture.db')
print("Database created successfully even without the CMD command!")
db.close()