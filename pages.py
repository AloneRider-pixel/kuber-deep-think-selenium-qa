from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import config

class KuberChat:
    def __init__(self, d):
        self.d = d
        self.wait = WebDriverWait(d, config.TIMEOUT)
    def _c(self, sel): return self.d.find_element(By.CSS_SELECTOR, sel)
    def enable_deep_think(self):
        t = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, config.DEEP_TOGGLE_SEL)))
        if t.get_attribute("aria-pressed") != "true":
            t.click()
        return t
    def deep_think_on(self):
        return self._c(config.DEEP_TOGGLE_SEL).get_attribute("aria-pressed") == "true"
    def ask(self, q):
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, config.INPUT_SEL))).send_keys(q)
        self._c(config.SEND_SEL).click()
    def answer_text(self):
        el = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, config.BOT_MSG_SEL)))
        return el.text
    def options(self):
        self.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, config.OPTION_SEL)))
        return self.d.find_elements(By.CSS_SELECTOR, config.OPTION_SEL)
    def choose(self, hint):
        for o in self.options():
            if hint.lower() in o.text.lower():
                o.click(); return o.text
        raise AssertionError(f"No option containing {hint!r}: {[o.text for o in self.options()]}")
    def feedback(self):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, config.FEEDBACK_SEL))).text
