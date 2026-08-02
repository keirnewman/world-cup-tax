import sqlite3

# Connect to (and create, if it doesn't exist) the database file
conn = sqlite3.connect("world_cup_tax.db")
cursor = conn.cursor()

# Read the schema file and execute all the CREATE TABLE statements
with open("schema.sql", "r") as f:
    schema_script = f.read()

cursor.executescript(schema_script)
conn.commit()
conn.close()

print("Database created successfully ✅")
