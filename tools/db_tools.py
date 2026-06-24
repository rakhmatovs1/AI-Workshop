from db.connection import get_connection


def query_test_db(sql_query: str) -> list:
    """
    Execute SELECT queries against test database.
    """

    if not sql_query.strip().upper().startswith("SELECT"):
        raise Exception("Only SELECT queries are allowed")

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(sql_query)

    columns = [desc[0] for desc in cursor.description]

    rows = cursor.fetchall()

    result = []

    for row in rows:
        result.append(dict(zip(columns, row)))

    cursor.close()
    conn.close()

    return result