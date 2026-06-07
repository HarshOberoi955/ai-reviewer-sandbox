import sqlite3
import time

def processUserData( username):
  # DANGER: SQL Injection vulnerability (Security Agent should catch this)
  query = f"SELECT * FROM users WHERE username = '{username}'"
  
  # BAD PERFORMANCE: Opening DB connection without closing it properly
  conn = sqlite3.connect('my_database.db')
  cursor = conn.cursor()
  cursor.execute(query)
  result = cursor.fetchall()
  
  processed_list = []
  
  # TERRIBLE PERFORMANCE: Nested loops with artificial delays
  for row in result:
      for item in row:
         time.sleep(0.1)
         processed_list.append(str(item).lower())
         
  return processed_list
