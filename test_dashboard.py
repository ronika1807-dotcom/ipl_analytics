import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mysql.connector

def test_database():
    print("Testing database connection...")
    try:
        conn = mysql.connector.connect(
            host="localhost", port=3306, user="root",
            password="Ronika@123", database="ipl_analytics"
        )
        cursor = conn.cursor()

        tables = ['bronze.points_table', 'bronze.batting_stats', 'bronze.bowling_stats',
                  'silver.points_table', 'silver.batting_stats', 'silver.bowling_stats',
                  'gold.team_performance', 'gold.player_leaderboard', 'gold.match_summary']

        for table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"  {table}: {count} rows")

        conn.close()
        print("Database test PASSED!")
        return True
    except Exception as e:
        print(f"Database test FAILED: {e}")
        return False

def test_streamlit():
    print("\nTesting Streamlit app...")
    try:
        import requests
        resp = requests.get("http://localhost:8501", timeout=5)
        if resp.status_code == 200:
            print("Streamlit server is running!")
            return True
        else:
            print(f"Streamlit returned status {resp.status_code}")
            return False
    except Exception as e:
        print(f"Streamlit test FAILED: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("IPL 2026 Analytics - Complete System Test")
    print("=" * 60)

    db_ok = test_database()

    import subprocess
    import time
    subprocess.Popen(["streamlit", "run", "6.streamlit_eda.py", "--server.port", "8501"])
    time.sleep(5)

    streamlit_ok = test_streamlit()

    print("\n" + "=" * 60)
    if db_ok and streamlit_ok:
        print("ALL TESTS PASSED!")
        print("Dashboard available at: http://localhost:8501")
    else:
        print("SOME TESTS FAILED!")
    print("=" * 60)
