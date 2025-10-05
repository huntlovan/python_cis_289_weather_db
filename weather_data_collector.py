import sqlite3
import csv
import random
from datetime import datetime, timedelta
import time

def create_connection(db_file):
    """Create a database connection to SQLite database"""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
    return conn

# need data for validation, so manually create some sample data
def generate_weather_data():
    # Sample counties data
    counties = [
        {"county": "Nassau", "state": "NY"},
        {"county": "Suffolk", "state": "NY"},
        {"county": "Westchester", "state": "NY"},
        {"county": "Kings", "state": "NY"}
    ]
    
    weather_data = []
    base_date = datetime.now() - timedelta(days=30)
    
    precip_types = ["Rain", "Snow", "Sleet", "None"]
    
    for county_info in counties:
        print(f"Generating weather data for {county_info['county']} County, {county_info['state']}...")
        
        for day in range(30):
            current_date = base_date + timedelta(days=day)
            
            # Generate precipitation data
            if random.random() < 0.3:  # 30% chance of precipitation
                precipitation = round(random.uniform(0.1, 25.0), 2)
                precip_type = random.choice(["Rain", "Snow", "Sleet"])
            else:
                precipitation = 0.0
                precip_type = "None"
            
            weather_data.append({
                'county': county_info['county'],
                'state': county_info['state'],
                'date': current_date.strftime('%Y-%m-%d'),
                'precipitation': precipitation,
                'precip_type': precip_type
            })
    
    return weather_data

# need sample data save to csv
def save_to_csv(weather_data, filename='weather_data.csv'):
    """Save weather data to CSV file"""
    fieldnames = ['county', 'state', 'date', 'precipitation', 'precip_type']
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(weather_data)
    
    print(f"Weather data saved to {filename}")

# need a function to populate the database with the sample data
def populate_database(csv_filename='weather_data.csv', db_filename='weather_tracking.db'):
   
    conn = create_connection(db_filename)
    if conn is None:
        print("Error: Could not connect to database")
        return
    
    cursor = conn.cursor()
    
    try:
        with open(csv_filename, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            location_data = []
            precipitation_data = []
            added_counties = set()
            
            for row in reader:
                # Prepare location data (avoid duplicates)
                county_key = row['county']
                if county_key not in added_counties:
                    location_data.append((
                        row['county'],
                        row['state']
                    ))
                    added_counties.add(county_key)
        
        # Insert location data
        cursor.executemany("""
            INSERT OR IGNORE INTO Location (county, state)
            VALUES (?, ?)
        """, location_data)
        
        # Prepare precipitation data
        with open(csv_filename, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            for row in reader:
                precipitation_data.append((
                    row['county'],  # location (foreign key to county)
                    row['date'],
                    float(row['precipitation']),
                    row['precip_type']
                ))
        
        # Insert precipitation data
        cursor.executemany("""
            INSERT OR REPLACE INTO Precipitation 
            (location, date, precipitation, precip_type)
            VALUES (?, ?, ?, ?)
        """, precipitation_data)
        
        conn.commit()
        print(f"Successfully inserted {len(location_data)} locations and {len(precipitation_data)} precipitation records")
        
    except Exception as e:
        print(f"Error populating database: {e}")
        conn.rollback()
    
    finally:
        conn.close()

def main():
    # Generate sample weather data
    weather_data = generate_weather_data()
    
    # Save to CSV
    save_to_csv(weather_data)
    
    # Populate database
    populate_database()
    

if __name__ == '__main__':
    main()