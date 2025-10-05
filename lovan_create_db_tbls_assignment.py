"""
* Name         : lovan_pyplot_plot_assignmentpy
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
# Imports go here if any


# Constants go here if any

# Function to find the CSV file in various possible locations
import sqlite3
from sqlite3 import Error

# This function creates a database connection and database if it doesn't already exist
def create_connection(db_file):
    """ create a database connection to the SQLite database
        specified by db_file
    :param db_file: database file
    :return: Connection object or None
    """
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except Error as e:
        print(e)

    return conn

def create_table(conn, create_table_sql):
    """ create a table from the create_table_sql statement
    :param conn: Connection object
    :param create_table_sql: a CREATE TABLE statement
    :return:
    """
    try:
        c = conn.cursor()
        c.execute(create_table_sql)
    except Error as e:
        print(e)
    
def create_table(conn, create_table_sql):
  
    try:
        c = conn.cursor()
        c.execute(create_table_sql)
    except Error as e:
        print(e)
        
database = "weather_tracking.db"
sql_create_unemployment_table = """ CREATE TABLE IF NOT EXISTS Unemployment (
                                        year integer NOT NULL,
                                        unemployment_rate real,
                                        county text,
                                        FOREIGN KEY (county) 
                                            REFERENCES County_data (county)
                                    ); """

sql_create_county_data_table = """CREATE TABLE IF NOT EXISTS County_data (
                                    county text PRIMARY KEY,
                                    mhi real NOT NULL
                                );"""

# create a database connection and database if it doesn't already exist
conn = create_connection(database)

# create tables
if conn is not None:
    # create County_data table
    create_table(conn, sql_create_county_data_table)

    # create Unemployment table
    create_table(conn, sql_create_unemployment_table)
else:
    print("Error! cannot create the database connection.")


# Now I can run a couple of bits of code to observe the tables I've created.  This one shows the information about the Unemployment table

cur = conn.cursor()
meta = cur.execute("PRAGMA table_info('Unemployment')")
for r in meta:
    print(r)
    
with sqlite3.connect('unemployment_by_county.db') as db:
    newline_indent = '\n   '
   
    cur = db.cursor()

    result = cur.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
    table_names = sorted(list(zip(*result))[0])
    print ("\ntables are:"+newline_indent+newline_indent.join(table_names))

    for table_name in table_names:
        result = cur.execute("PRAGMA table_info('%s')" % table_name).fetchall()
        column_names = list(zip(*result))[1]
        print (("\ncolumn names for %s:" % table_name)
               +newline_indent
               +(newline_indent.join(column_names)))