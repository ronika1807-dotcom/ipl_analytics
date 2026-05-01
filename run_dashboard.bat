@echo off
cd /d "C:\Users\Admin\OneDrive\Desktop\Project"
set PATH=%PATH%;C:\Users\Admin\AppData\Local\Programs\Python\Python312\Scripts
streamlit run 6.streamlit_eda.py --server.port 8501
pause
