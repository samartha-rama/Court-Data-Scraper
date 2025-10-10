# scraper_district.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
from scraper_state import DISTRICT_COURTS  # This must have all districts & URLs

def fetch_district_causelist(state, district):
    """
    Fetch cause list from District Courts of India (old method).

    Args:
        state (str): State name
        district (str): District name

    Returns:
        pd.DataFrame: Cause list table
    """
    try:
        url = DISTRICT_COURTS[state][district]
    except KeyError:
        print(f"No URL found for {district}, {state}")
        return pd.DataFrame()

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(url)
    wait = WebDriverWait(driver, 15)

    # Click GET DETAILS button
    try:
        # Many districts have button ID 'getlistbtn'
        get_btn = wait.until(EC.element_to_be_clickable((By.ID, "getlistbtn")))
        get_btn.click()
        time.sleep(2)  # wait for table to load
    except:
        print("GET DETAILS button not found or page did not load")
        driver.quit()
        return pd.DataFrame()

    # Extract table rows
    try:
        table = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//table[contains(@class,'table-striped')]")
        ))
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
    df = fetch_district_causelist("Karnataka", "Bengaluru Urban")
    print(df)
    df.to_csv("karnataka_bengaluru_district_causelist.csv", index=False)
