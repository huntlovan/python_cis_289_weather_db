"""
* Name         : lovan_weather_database_setup.py
* Author       : Hunter Lovan
* Created      : 10/04/2025
* Description  : create a database with two tables.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""  
#todo:
#For this assignment, you'll be creating a simple database with two tables from Python
#Directions:
# After importing the data integration module create a database called weather_tracking
# In the database, create a table called Precipitation
# The table should have the columns: location (foreign key to county in Location table), date (text), precipitation (float), precip_type(text)
# In the database, create another table called Location
# The table should have the columns county (primary key)(text), state (text)
# Output the database information in the console with your program (table names and column names)

# Constants go here if any

# imports go here
import sqlite3
import os

# Functions go here for reuse
def create_connection(db_file):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"Connected to SQLite database: {db_file}")
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
    return conn

def create_tables(conn):
    """Create Location and Precipitation tables"""    
    # Location table - county as primary key
    location_table = """
    CREATE TABLE IF NOT EXISTS Location (
        county TEXT PRIMARY KEY,
        state TEXT NOT NULL
    );
    """
    
    # Precipitation table - location references county in Location table
    precipitation_table = """
    CREATE TABLE IF NOT EXISTS Precipitation (
        precipitation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        location TEXT NOT NULL,
        date TEXT NOT NULL,
        precipitation REAL NOT NULL,
        precip_type TEXT,
        FOREIGN KEY (location) REFERENCES Location (county)
    );
    """
    
    try:
        cursor = conn.cursor()
        cursor.execute(location_table)
        cursor.execute(precipitation_table)
        conn.commit()
        print("Tables created successfully!")
        return True
    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")
        return False

def display_database_info(conn):
    """Display database table names and column information"""
    cursor = conn.cursor()
    
    print("\n" + "="*60)
    print("DATABASE INFORMATION")
    print("="*60)
    
    # Get all table names
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    
    print(f"Database: weather_tracking")
    print(f"Number of tables: {len(tables)}")
    print("\nTABLE INFORMATION:")
    print("-" * 40)
    
    for table in tables:
        table_name = table[0]
        print(f"\nTable: {table_name}")
        
        # Get column information for each table
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()
        
        print("Columns:")
        for col in columns:
            col_id, col_name, col_type, not_null, default_val, primary_key = col
            pk_indicator = " (PRIMARY KEY)" if primary_key else ""
            nn_indicator = " NOT NULL" if not_null else ""
            print(f"  • {col_name}: {col_type}{pk_indicator}{nn_indicator}")
        
        # Get foreign key information
        cursor.execute(f"PRAGMA foreign_key_list({table_name});")
        foreign_keys = cursor.fetchall()
        if foreign_keys:
            print("Foreign Keys:")
            for fk in foreign_keys:
                fk_id, seq, table_ref, from_col, to_col, on_update, on_delete, match = fk
                print(f"  • {from_col} REFERENCES {table_ref}({to_col})")

def main():
    """Main function to set up the database"""
    database = 'weather_tracking.db'
    
    # Create database connection
    conn = create_connection(database)
    
    if conn is not None:
        # Create tables
        if create_tables(conn):
            print("Database setup completed successfully!")
            # Display database information
            display_database_info(conn)
        else:
            print("Failed to create tables.")
        
        conn.close()
    else:
        print("Error! Cannot create the database connection.")

if __name__ == '__main__':
    main()