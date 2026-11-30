import os, pathlib, pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import config

@pytest.fixture(scope="session")
def base_url():
    if config.BASE_URL:
        return config.BASE_URL
    return (pathlib.Path(__file__).parent / "mock_index.html").resolve().as_uri()

@pytest.fixture
def driver(base_url):
    o = Options()
    if config.HEADLESS: o.add_argument("--headless=new")
    o.add_argument("--no-sandbox"); o.add_argument("--window-size=1280,900")
    d = webdriver.Chrome(options=o)
    d.get(base_url)
    yield d
    d.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    out = yield
    rep = out.get_result()
    d = item.funcargs.get("driver")
    if rep.when == "call" and rep.failed and d:
        p = pathlib.Path("logs"); p.mkdir(exist_ok=True)
        d.save_screenshot(str(p / f"FAIL_{item.name}.png"))
