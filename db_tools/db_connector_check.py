import sqlite3
import sys
import os

def check_sqlite_db(db_path, query="SELECT name FROM sqlite_master WHERE type='table';"):
    """
    Checks connection to a SQLite database and executes a sanity query.
    
    Args:
        db_path (str): Path to the SQLite database file.
        query (str): SQL query to execute for verification.
    """
    if not os.path.exists(db_path):
        print(f"[-] Error: Database file not found at {db_path}")
        return

    try:
        print(f"[*] Connecting to SQLite database: {db_path}")
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        print(f"[*] Executing query: {query}")
        cursor.execute(query)
        results = cursor.fetchall()
        
        print(f"[+] Connection successful. Query results:")
        if not results:
            print("    (No results returned)")
        for row in results:
            print(f"    {row}")
            
        conn.close()
    except sqlite3.Error as e:
        print(f"[!] SQLite error: {e}")
    except Exception as e:
        print(f"[!] An unexpected error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python db_tools/db_connector_check.py <db_path> [query]")
        print("Example: python db_tools/db_connector_check.py test.db 'SELECT * FROM users LIMIT 5'")
        sys.exit(1)
        
    path = sys.argv[1]
    sql_query = sys.argv[2] if len(sys.argv) > 2 else "SELECT name FROM sqlite_master WHERE type='table';"
    
    check_sqlite_db(path, sql_query)
