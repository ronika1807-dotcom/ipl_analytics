import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
import streamlit as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans
import numpy as np

# Database connection
try:
    import mysql.connector
    from mysql.connector import Error

    HOST = os.getenv("DB_HOST", "localhost")
    PORT = int(os.getenv("DB_PORT", "3306"))
    USER = os.getenv("DB_USER", "root")
    PASSWORD = os.getenv("DB_PASSWORD", "Ronika@123")
    DATABASE = os.getenv("DB_NAME", "ipl_analytics")

    def get_connection(use_db=True):
        try:
            conn = mysql.connector.connect(
                host=HOST, port=PORT, user=USER,
                password=PASSWORD,
                database=DATABASE if use_db else None
            )
            if conn.is_connected():
                return conn
        except Error as e:
            st.error(f"Connection error: {e}")
            return None
except Exception as e:
    st.error(f"Failed to import mysql.connector: {e}")

st.set_page_config(page_title="IPL 2026 Analytics", layout="wide")
st.title("IPL 2026 — Data Analytics Dashboard")

@st.cache_data
def load_data():
    try:
        conn = get_connection()
        if conn is None:
            st.warning("Database not available. Using sample data.")
            return get_sample_data()

        cursor = conn.cursor()

        cursor.execute("SELECT pos, team, grp, pld, w, l, pts, nrr, win_pct, nrr_tier, form_label, qualification FROM gold.team_performance")
        teams = pd.DataFrame(cursor.fetchall(),
            columns=['pos','team','grp','pld','w','l','pts','nrr','win_pct','nrr_tier','form_label','qualification'])

        cursor.execute("SELECT player, team, stat_type, stat_value, rank_pos, performance_label FROM gold.player_leaderboard")
        players = pd.DataFrame(cursor.fetchall(),
            columns=['player','team','stat_type','stat_value','rank_pos','performance_label'])

        conn.close()
        return teams, players
    except Exception as e:
        st.warning(f"Error loading data: {e}. Using sample data.")
        return get_sample_data()

def get_sample_data():
    teams = pd.DataFrame({
        'pos': [1,2,3,4,5,6,7,8,9,10],
        'team': ['Punjab Kings', 'Royal Challengers Bengaluru', 'Sunrisers Hyderabad',
                'Rajasthan Royals', 'Gujarat Titans', 'Chennai Super Kings',
                'Delhi Capitals', 'Kolkata Knight Riders', 'Mumbai Indians', 'Lucknow Super Giants'],
        'grp': ['A','A','B','A','B','A','B','A','B','B'],
        'pld': [8,9,9,9,9,8,8,8,8,8],
        'w': [6,6,6,6,5,3,3,2,2,2],
        'l': [1,3,3,3,4,5,5,5,6,6],
        'pts': [13,12,12,12,10,6,6,5,4,4],
        'nrr': [1.043, 1.42, 0.832, 0.617, -0.192, -0.121, -1.06, -0.751, -0.784, -1.106],
        'win_pct': [75.0, 66.67, 66.67, 66.67, 55.56, 37.5, 37.5, 25.0, 25.0, 25.0],
        'nrr_tier': ['Strong','Strong','Strong','Strong','Weak','Weak','Poor','Poor','Poor','Poor'],
        'form_label': ['In Form','Average','Average','Average','Average','Struggling','Struggling','Struggling','Struggling','Struggling'],
        'qualification': ['Qualifier 1','Eliminated','Eliminator','Eliminated','Eliminated','Eliminated','Eliminated','Eliminated','Eliminated','Eliminated']
    })

    players = pd.DataFrame({
        'player': ['Abhishek Sharma', 'Heinrich Klaasen', 'Vaibhav Sooryavanshi', 'Virat Kohli', 'Shubman Gill',
                   'Bhuvneshwar Kumar', 'Eshan Malinga', 'Jofra Archer'],
        'team': ['Sunrisers Hyderabad', 'Sunrisers Hyderabad', 'Rajasthan Royals', 'Royal Challengers Bengaluru', 'Gujarat Titans',
                 'Royal Challengers Bengaluru', 'Sunrisers Hyderabad', 'Rajasthan Royals'],
        'stat_type': ['Batting','Batting','Batting','Batting','Batting','Bowling','Bowling','Bowling'],
        'stat_value': [425, 414, 400, 379, 373, 17, 15, 14],
        'rank_pos': [1,2,3,4,5,1,2,3],
        'performance_label': ['Elite','Elite','Elite','Elite','Elite','Elite','Elite','Elite']
    })

    return teams, players

teams, players = load_data()

if teams.empty:
    st.error("No data found. Please run the pipeline scripts first!")
    st.stop()

batters = players[players['stat_type'] == 'Batting'].reset_index(drop=True)
bowlers = players[players['stat_type'] == 'Bowling'].reset_index(drop=True)

# ── SECTION 1: TABLES ────────────────────────────────────────────────────────
st.header("1. Data Tables")
c1, c2 = st.columns(2)

with c1:
    st.subheader("Points Table")
    st.dataframe(teams[['pos','team','pld','w','l','pts','nrr','win_pct','qualification']]
                 .rename(columns={'pos':'Pos','team':'Team','pld':'P','w':'W','l':'L',
                                  'pts':'Pts','nrr':'NRR','win_pct':'Win%','qualification':'Status'}),
                 width='stretch', hide_index=True)

with c2:
    st.subheader("Player Leaderboard")
    st.dataframe(players[['player','team','stat_type','stat_value','performance_label']]
                 .rename(columns={'player':'Player','team':'Team','stat_type':'Type',
                                  'stat_value':'Value','performance_label':'Label'}),
                 width='stretch', hide_index=True)

# ── SECTION 2: CHARTS ────────────────────────────────────────────────────────
st.header("2. Visualisations")
c3, c4, c5 = st.columns(3)

with c3:
    st.subheader("Wins by Team")
    fig, ax = plt.subplots(figsize=(5, 4))
    colors = ['#2ecc71' if q == 'Qualifier 1' else '#f39c12' if q == 'Eliminator' else '#e74c3c'
              for q in teams['qualification']]
    ax.barh(teams['team'], teams['w'], color=colors)
    ax.set_xlabel("Wins")
    ax.invert_yaxis()
    ax.set_title("Wins (Green=Q1, Orange=Elim, Red=Out)")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with c4:
    st.subheader("Top Run Scorers")
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar(batters['player'], batters['stat_value'], color='#3498db')
    ax.set_ylabel("Runs")
    ax.set_title("Top Batsmen — IPL 2026")
    plt.xticks(rotation=25, ha='right', fontsize=8)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with c5:
    st.subheader("NRR vs Win %")
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.scatter(teams['nrr'], teams['win_pct'], s=100, color='#9b59b6')
    for _, row in teams.iterrows():
        ax.annotate(row['team'].split()[-1], (row['nrr'], row['win_pct']),
                    fontsize=7, ha='center', va='bottom')
    ax.set_xlabel("NRR")
    ax.set_ylabel("Win %")
    ax.set_title("NRR vs Win%")
    ax.axvline(0, color='grey', linestyle='--', linewidth=0.8)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ── SECTION 3: PREDICTIONS ───────────────────────────────────────────────────
st.header("3. Predictions & Insights")
p1, p2, p3 = st.columns(3)

with p1:
    st.subheader("Predict: Points from Wins")
    X = teams[['w']].values
    y = teams['pts'].values
    model = LinearRegression().fit(X, y)
    wins_input = st.slider("Wins", 0, 7, 3)
    predicted_pts = round(float(model.predict([[wins_input]])[0]), 1)
    st.metric("Predicted Points", predicted_pts)
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.scatter(teams['w'], teams['pts'], color='#e67e22', s=60, label='Actual')
    xs = np.linspace(0, 7, 50)
    ax.plot(xs, model.predict(xs.reshape(-1,1)), color='black', linewidth=1.5, label='Trend')
    ax.axvline(wins_input, color='blue', linestyle='--', linewidth=1)
    ax.scatter([wins_input], [predicted_pts], color='blue', s=80, zorder=5)
    ax.set_xlabel("Wins"); ax.set_ylabel("Points")
    ax.legend(fontsize=7)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with p2:
    st.subheader("Projected Next Match Score")
    st.markdown("Based on current run tally, projected next-match contribution (10% of total):")
    batters['projected'] = (batters['stat_value'] * 0.10).round(1)
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.barh(batters['player'], batters['projected'], color='#1abc9c')
    ax.set_xlabel("Projected Runs")
    ax.invert_yaxis()
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.dataframe(batters[['player','stat_value','projected']]
                 .rename(columns={'player':'Player','stat_value':'Total Runs','projected':'Projected'}),
                 hide_index=True, width='stretch')

with p3:
    st.subheader("Cluster: Team Types (KMeans)")
    features = teams[['win_pct','nrr','pts']].copy()
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10).fit(features)
    teams['cluster'] = kmeans.labels_
    cluster_map = {i: f"Group {chr(65+i)}" for i in range(3)}
    teams['cluster_label'] = teams['cluster'].map(cluster_map)
    colors_k = ['#e74c3c','#3498db','#2ecc71']
    fig, ax = plt.subplots(figsize=(4, 3))
    for i in range(3):
        sub = teams[teams['cluster'] == i]
        ax.scatter(sub['win_pct'], sub['pts'], label=cluster_map[i],
                   color=colors_k[i], s=80)
        for _, row in sub.iterrows():
            ax.annotate(row['team'].split()[-1], (row['win_pct'], row['pts']),
                        fontsize=6, ha='center', va='bottom')
    ax.set_xlabel("Win %"); ax.set_ylabel("Points")
    ax.legend(fontsize=7)
    ax.set_title("Team Clusters")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.dataframe(teams[['team','cluster_label']]
                 .rename(columns={'team':'Team','cluster_label':'Cluster'}),
                 hide_index=True, width='stretch')

st.caption("Data Source: Wikipedia | Pipeline: Bronze → Silver → Gold | Built with Streamlit")
