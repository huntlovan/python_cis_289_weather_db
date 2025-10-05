import sqlite3
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime
import numpy as np

def create_connection(db_file):
    """Create a database connection to SQLite database"""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
    return conn

def fetch_precipitation_data(db_filename='weather_tracking.db'):
    """Fetch precipitation data from database"""
    conn = create_connection(db_filename)
    if conn is None:
        print("Error: Could not connect to database")
        return None
    
    query = """
    SELECT 
        l.county,
        l.state,
        p.date,
        p.precipitation,
        p.precip_type
    FROM Precipitation p
    JOIN Location l ON p.location = l.county
    ORDER BY l.county, p.date
    """
    
    try:
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    except Exception as e:
        print(f"Error fetching data: {e}")
        conn.close()
        return None

def create_precipitation_visualization(df):
    """Create comprehensive precipitation visualization"""
    if df is None or df.empty:
        print("No data available for visualization")
        return
    
    # Convert date column to datetime
    df['date'] = pd.to_datetime(df['date'])
    
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('Weather Data Analysis - 30 Days', fontsize=16, fontweight='bold')
    
    # 1. Precipitation over time by county (line plot)
    ax1 = axes[0, 0]
    counties = df['county'].unique()
    colors = plt.cm.Set1(np.linspace(0, 1, len(counties)))
    
    for i, county in enumerate(counties):
        county_data = df[df['county'] == county]
        ax1.plot(county_data['date'], county_data['precipitation'], 
                marker='o', label=f"{county} County", color=colors[i], linewidth=2)
    
    ax1.set_title('Daily Precipitation by County', fontweight='bold')
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Precipitation (mm)')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis='x', rotation=45)
    
    # 2. Total precipitation by county (bar chart)
    ax2 = axes[0, 1]
    total_precip = df.groupby('county')['precipitation'].sum()
    bars = ax2.bar(total_precip.index, total_precip.values, color=colors[:len(total_precip)])
    ax2.set_title('Total Precipitation by County (30 days)', fontweight='bold')
    ax2.set_xlabel('County')
    ax2.set_ylabel('Total Precipitation (mm)')
    
    # Add value labels on bars
    for i, bar in enumerate(bars):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{height:.1f}mm', ha='center', va='bottom')
    
    # 3. Precipitation type distribution
    ax3 = axes[1, 0]
    precip_counts = df['precip_type'].value_counts()
    ax3.pie(precip_counts.values, labels=precip_counts.index, autopct='%1.1f%%', startangle=90)
    ax3.set_title('Precipitation Type Distribution', fontweight='bold')
    
    # 4. Average daily precipitation by county
    ax4 = axes[1, 1]
    avg_precip = df.groupby('county')['precipitation'].mean()
    bars = ax4.bar(avg_precip.index, avg_precip.values, color=colors[:len(avg_precip)])
    ax4.set_title('Average Daily Precipitation by County', fontweight='bold')
    ax4.set_xlabel('County')
    ax4.set_ylabel('Average Precipitation (mm)')
    
    # Add value labels on bars
    for i, bar in enumerate(bars):
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                f'{height:.1f}mm', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('weather_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def print_data_summary(df):
    """Print summary statistics of the weather data"""
    if df is None or df.empty:
        print("No data available for summary")
        return
    
    print("\n" + "="*60)
    print("WEATHER DATA SUMMARY")
    print("="*60)
    
    # Basic info
    print(f"Data Period: {df['date'].min()} to {df['date'].max()}")
    print(f"Counties Analyzed: {', '.join(df['county'].unique())}")
    print(f"Total Records: {len(df)}")
    
    # Summary by county
    print("\nSUMMARY BY COUNTY:")
    print("-" * 40)
    
    for county in df['county'].unique():
        county_data = df[df['county'] == county]
        rainy_days = len(county_data[county_data['precipitation'] > 0])
        
        print(f"\n{county} County:")
        print(f"  • Total Precipitation: {county_data['precipitation'].sum():.1f} mm")
        print(f"  • Average Daily Precipitation: {county_data['precipitation'].mean():.1f} mm")
        print(f"  • Rainy Days: {rainy_days}/30 days ({rainy_days/30*100:.1f}%)")
        print(f"  • Max Single Day Precipitation: {county_data['precipitation'].max():.1f} mm")
        
        # Precipitation type breakdown
        precip_types = county_data['precip_type'].value_counts()
        print(f"  • Precipitation Types:")
        for ptype, count in precip_types.items():
            print(f"    - {ptype}: {count} days ({count/30*100:.1f}%)")

def main():
    """Main function to visualize weather data"""
    print("Loading weather data from database...")
    
    # Fetch data from database
    df = fetch_precipitation_data()
    
    if df is not None and not df.empty:
        print(f"Successfully loaded {len(df)} records")
        
        # Print summary
        print_data_summary(df)
        
        # Create visualizations
        print("\nGenerating visualizations...")
        create_precipitation_visualization(df)
        
        print("\nVisualization complete! Check 'weather_analysis.png' for the saved chart.")
        
    else:
        print("No data found. Please run weather_data_collector.py first to populate the database.")

if __name__ == '__main__':
    main()