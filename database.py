def get_user_data(username):
    # DANGEROUS: SQL Injection vulnerability!
    db_connection = connect_to_database()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    result = db_connection.execute(query)
    return result
