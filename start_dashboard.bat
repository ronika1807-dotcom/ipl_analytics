@echo off
cd /d "C:\Users\Admin\OneDrive\Desktop\Project"
echo Starting IPL 2026 Analytics Dashboard...
start http://localhost:8501
streamlit run 6.streamlit_eda.py --server.port 8501
pause
