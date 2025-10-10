# scraper_highcourt.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
from scraper_state import HIGHCOURT_URLS  # Make sure this has all High Court URLs

def fetch_highcourt_causelist(state, bench=None, case_type=None, case_number=None, year=None):
    """
    Fetch cause list from High Courts of India (old working method).

    Args:
        state (str): State name
        bench (str, optional): Bench name
        case_type (str, optional): Case type
        case_number (str, optional): Case number
        year (str, optional): Year

    Returns:
        pd.DataFrame: Cause list table
    """

    if state not in HIGHCOURT_URLS:
        print(f"No URL found for state: {state}")
        return pd.DataFrame()

    url = HIGHCOURT_URLS[state]

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(url)
    wait = WebDriverWait(driver, 15)

    # Select bench if exists
    try:
        bench_dropdown = wait.until(EC.presence_of_element_located((By.ID, "bench")))
        if bench:
            bench_options = [o.text.strip() for o in bench_dropdown.find_elements(By.TAG_NAME, "option")]
            if bench in bench_options:
                Select(bench_dropdown).select_by_visible_text(bench)
        time.sleep(1)
    except:
        # Some High Courts may not have bench dropdown
        pass

    # Fill optional fields if available
    try:
        if case_type:
            driver.find_element(By.ID, "case_type").send_keys(case_type)
        if case_number:
            driver.find_element(By.ID, "case_no").send_keys(case_number)
        if year:
            driver.find_element(By.ID, "case_year").send_keys(str(year))
    except:
        pass

    # Click GET DETAILS button
    try:
        get_btn = wait.until(EC.element_to_be_clickable((By.ID, "getData")))
        get_btn.click()
        time.sleep(2)  # Wait for table to load
    except:
        print("GET DETAILS button not found or page did not load")
        driver.quit()
        return pd.DataFrame()

    # Extract table
    try:
        table = wait.until(EC.presence_of_element_located((By.XPATH, "//table[contains(@class,'table-striped')]")))
        rows = table.find_elements(By.TAG_NAME, "tr")
        headers = [th.text.strip() for th in rows[0].find_elements(By.TAG_NAME, "th")]
        data = []
        for row in rows[1:]:
            cols = row.find_elements(By.TAG_NAME, "td")
            data.append([c.text.strip() for c in cols])
        df = pd.DataFrame(data, columns=headers)
    except:
        print("No table found or table could not be parsed")
        df = pd.DataFrame()

    driver.quit()
    return df

# Example usage
if __name__ == "__main__":
    df = fetch_highcourt_causelist("Karnataka", bench="Bengaluru Bench", case_type="Civil", case_number="123", year="2023")
    print(df)
    df.to_csv("karnataka_bengaluru_highcourt_causelist.csv", index=False)
