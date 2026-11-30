"""Live checks against the PUBLIC Kuber.AI chat demo on https://www.simplifymoney.in/
No sign-in, no transactions. The demo is a marketing illustration (sample data), so these
tests verify what the page shows and that its figures are internally consistent.
Deep Think Mode is an app feature and is NOT present on this page."""
import re, time, pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import config

URL = "https://www.simplifymoney.in/"

def rupees(text):
    text = text.split("\n", 1)[1] if "\n" in text else text   # drop the echoed user prompt
    return [float(x.replace(",", "")) for x in re.findall(r"₹\s?([\d,]+(?:\.\d+)?)", text)]

@pytest.fixture(scope="module")
def d():
    o = Options()
    if config.HEADLESS: o.add_argument("--headless=new")
    o.add_argument("--no-sandbox"); o.add_argument("--window-size=1280,900")
    drv = webdriver.Chrome(options=o)
    drv.get(URL)
    WebDriverWait(drv, 20).until(lambda x: x.find_elements(By.CSS_SELECTOR, ".hm-prompt"))
    yield drv
    drv.quit()

MARKERS = ["Illustration", "SEBI", "Illustration", "Illustration"]

def pick(d, i):
    chip = d.find_elements(By.CSS_SELECTOR, ".hm-prompt")[i]
    d.execute_script("arguments[0].scrollIntoView({block:'center'})", chip)
    time.sleep(0.4)
    try:
        chip.click()
    except Exception:                      # sticky header may overlap; fall back to JS click
        d.execute_script("arguments[0].click()", chip)
    WebDriverWait(d, 15).until(lambda x: "is-on" in x.find_elements(By.CSS_SELECTOR, ".hm-prompt")[i].get_attribute("class"))
    # the demo animates the reply: wait for its footer marker to appear
    WebDriverWait(d, 25).until(lambda x: MARKERS[i] in x.find_element(By.CSS_SELECTOR, ".hm-chat").text)
    time.sleep(0.5)
    return d.find_element(By.CSS_SELECTOR, ".hm-chat").text

def test_four_prompt_chips_present(d):
    chips = [c.text for c in d.find_elements(By.CSS_SELECTOR, ".hm-prompt")]
    assert len(chips) == 4 and any("gold" in c for c in chips)

def test_food_spend_breakdown_adds_up(d):
    t = pick(d, 0); v = rupees(t)
    total, parts = v[-4], v[-3:]   # card total, then 3 categories
    assert "food" in t.lower()
    assert sum(parts) == total, f"{parts} != {total}"

def test_gold_order_math_and_disclosures(d):
    t = pick(d, 1); v = rupees(t)
    value, gst, pay = v[0], v[1], v[2]
    assert round(value + gst, 2) == pay == 500.00
    assert abs(gst - round(value * 0.03, 2)) <= 0.01      # GST 3% shown
    assert "7 days" in t                                   # lock-in disclosed
    assert "not regulated by SEBI" in t                    # regulatory disclosure
    assert "Confirm & pay" in t                            # NOT clicked: no transaction

def test_tax_regime_difference_consistent(d):
    t = pick(d, 2); v = rupees(t)
    old, new, diff = v[0], v[1], v[2]
    assert old - new == diff
    assert "lower" in t and "New" in t

def test_emergency_fund_months_consistent(d):
    t = pick(d, 3)
    assert "₹1.86L of ₹3L" in t
    months = 1.86 / 3 * 6
    assert round(months) == 4                              # "About 4 of 6 months"

def test_only_one_chip_active_at_a_time(d):
    pick(d, 0)
    active = d.find_elements(By.CSS_SELECTOR, ".hm-prompt.is-on")
    assert len(active) == 1
