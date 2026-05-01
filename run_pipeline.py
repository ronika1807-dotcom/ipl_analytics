import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import subprocess
import time

scripts = [
    ('2.database_connection.py', 'Creating database and schemas'),
    ('1.data_extraction.py', 'Extracting data from Wikipedia'),
    ('3.data_loading_bronze.py', 'Loading Bronze layer'),
    ('4.data_cleaning_silver.py', 'Cleaning to Silver layer'),
    ('5.data_transform_gold.py', 'Transforming to Gold layer'),
]

print("=" * 60)
print("IPL 2026 Analytics - Pipeline Runner")
print("=" * 60)

for script, desc in scripts:
    print(f"\n{desc}...")
    result = subprocess.run([sys.executable, script], cwd=os.path.dirname(os.path.abspath(__file__)),
                          capture_output=True, text=True)
    if result.returncode == 0:
        print(f"  [OK] {script}")
    else:
        print(f"  [ERROR] {script}")
        print(result.stderr)
        sys.exit(1)

print("\n" + "=" * 60)
print("Pipeline completed successfully!")
print("=" * 60)
print("\nTo start the dashboard, run:")
print("  streamlit run 6.streamlit_eda.py")
print("  or double-click start_dashboard.bat")
print("\nDashboard will be available at: http://localhost:8501")
