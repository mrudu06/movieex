import psycopg2
import requests
import json
import time

# --- CONFIGURATION ---
OMDB_API_KEY = "YOUR_OMDB_KEY_HERE"  # <--- Paste your key here
DB_NAME = "your_db_name"             # <--- Your Postgres DB Name
DB_USER = "postgres"                 # <--- Your Postgres Username
DB_PASS = "password"                 # <--- Your Postgres Password
DB_HOST = "localhost"

def get_db_connection():
    """Establishes connection to PostgreSQL"""
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        host=DB_HOST
    )
    return conn

def fetch_and_store_movies():
    conn = get_db_connection()
    cur = conn.cursor()
    
    print("🚀 Starting Data Ingestion...")

    # We will search for 'Action' movies to get a list of valid IDs
    # OMDB returns 10 results per page. We'll grab 5 pages = 50 movies.
    for page in range(1, 6): 
        search_url = f"http://www.omdbapi.com/?s=action&type=movie&page={page}&apikey={OMDB_API_KEY}"
        
        response = requests.get(search_url)
        data = response.json()

        if 'Search' in data:
            for item in data['Search']:
                imdb_id = item['imdbID']
                
                # Now perform a specific fetch for this ID to get FULL details
                # (The search result is just a summary, we want the full blob)
                detail_url = f"http://www.omdbapi.com/?i={imdb_id}&apikey={OMDB_API_KEY}"
                movie_details = requests.get(detail_url).json()
                
                # --- THE MAGIC PART ---
                # We dump the Python dictionary into a JSON string
                # and insert it into the JSONB column.
                cur.execute(
                    "INSERT INTO raw_movies (movie_data) VALUES (%s)",
                    (json.dumps(movie_details),)
                )
                
                print(f"✅ Inserted: {movie_details.get('Title', 'Unknown')}")
                
        else:
            print(f"⚠️ No results found on page {page}")

    # Commit the transaction and close
    conn.commit()
    cur.close()
    conn.close()
    print("\n🎉 Mission Complete: 50 Movies stored in raw_movies table.")

if __name__ == "__main__":
    fetch_and_store_movies()