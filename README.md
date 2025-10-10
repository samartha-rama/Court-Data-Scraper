# Court Data Scraper

This project fetches case details and downloads judgments/orders from Indian High Courts and District Courts via official eCourts portals.  

---

## Features

- Simple UI to input:
  - Case Type
  - Case Number
  - Year
  - Select State & District
  - Select Bench
- Fetches case details including:
  - Parties’ names
  - Filing date
  - Next hearing date
  - Case status
- Downloads judgments/orders as PDF
- Stores queries and raw responses locally (SQLite/Postgres)
- Displays parsed details on UI for review and download

---

## Supported Courts

- Currently: Bangalore High Court  
- Future plan: Extend to all High Courts and District Courts in India

---

## How to Run

### Prerequisites
- Python 3.x (or Node.js if you used JavaScript)
- Install dependencies:
  ```bash
  pip install -r requirements.txt   # Python
    or
  npm install                       # Node.js

## Run the App
- python app.py    # Python
# OR
- node server.js   # Node.js
  Open your browser and navigate to http://localhost:5000 (or whichever port your app uses).

---

## Limitations

->Currently works only for Bangalore High Court.
->Other courts and edge cases may not be fully  -    -supported
->Error handling is basic for invalid numbers or -unavailable data

---

## Author

**A S Samartha Rama**  
GitHub: [https://github.com/samartha-rama](https://github.com/samartha-rama)  
Email: samartharama7@gmail.com