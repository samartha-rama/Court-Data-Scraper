# court_scraper_ui.py

import streamlit as st
from scraper_state import HIGHCOURT_BENCHES, DISTRICT_COURTS, HIGHCOURT_URLS
from scraper_highcourt import fetch_highcourt_causelist
from scraper_district import fetch_district_causelist

# --- Database Setup ---
import sqlite3
import pandas as pd
import json
from datetime import datetime

# Connect (creates database if not exists)
conn = sqlite3.connect("causelist.db")
c = conn.cursor()

# Create table for high court queries
c.execute("""
CREATE TABLE IF NOT EXISTS highcourt_queries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    bench TEXT,
    case_type TEXT,
    case_number TEXT,
    year TEXT,
    raw_response TEXT,
    created_at TEXT
)
""")
conn.commit()

# Function to save query
def save_highcourt_query(state, bench, case_type, case_number, year, raw_data):
    c.execute("""
    INSERT INTO highcourt_queries (state, bench, case_type, case_number, year, raw_response, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (state, bench, case_type, case_number, year, json.dumps(raw_data), datetime.now()))
    conn.commit()

# --- Streamlit UI ---
st.title("Indian Courts Cause List Scraper")

# Step 1: Select State
state = st.selectbox("Select State", list(HIGHCOURT_URLS.keys()))

if state:
    # Step 2: Select Court Type
    court_type = st.radio("Select Court Type", ["High Court", "District Court"])

    if court_type == "High Court":
        benches = HIGHCOURT_BENCHES.get(state, [])
        bench = st.selectbox("Select High Court Bench", benches) if benches else None
        if not benches:
            st.warning("High Court bench not available for this state.")

        # Optional Inputs
        case_type = st.text_input("Case Type (Optional)")
        case_number = st.text_input("Case Number (Optional)")
        year = st.text_input("Year (Optional)")

        if st.button("Fetch High Court Cause List"):
            if bench:
                # Fetch data
                df = fetch_highcourt_causelist(
                    state, bench, case_type=case_type, case_number=case_number, year=year
                )

                # Save raw data to database
                raw_data = df.to_dict(orient="records") if not df.empty else {}
                save_highcourt_query(state, bench, case_type, case_number, year, raw_data)

                if not df.empty:
                    st.dataframe(df)
                    st.download_button(
                        "Download CSV",
                        df.to_csv(index=False),
                        file_name=f"{state}_{bench}_highcourt.csv"
                    )
                    st.success("High Court Cause List fetched successfully!")
                else:
                    st.warning("No data found for the selected bench.")

    else:
        # District Court Selection
        districts = DISTRICT_COURTS.get(state, {})
        district = st.selectbox("Select District Court", list(districts.keys())) if districts else None
        if not districts:
            st.warning("District Courts not available for this state.")

        if st.button("Fetch District Court Cause List"):
            if district:
                df = fetch_district_causelist(state, district)
                if not df.empty:
                    st.dataframe(df)
                    st.download_button(
                        "Download CSV",
                        df.to_csv(index=False),
                        file_name=f"{state}_{district}_district.csv"
                    )
                    st.success("District Court Cause List fetched successfully!")
                else:
                    st.warning("No data found for the selected district.")
