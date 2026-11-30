import logging, pytest
import config
from pages import KuberChat
log = logging.getLogger("kuber")

def test_deep_think_can_be_enabled(driver):
    c = KuberChat(driver)
    c.enable_deep_think()
    assert c.deep_think_on()

def test_deep_think_qna_end_to_end(driver):
    c = KuberChat(driver)
    c.enable_deep_think()
    c.ask(config.QUESTION)
    ans = c.answer_text()
    log.info("answer: %s", ans[:200])
    assert len(ans) > 20, "empty/too short answer"
    picked = c.choose(config.CORRECT_OPTION_HINT)
    log.info("picked option: %s", picked)
    fb = c.feedback()
    assert "correct" in fb.lower() and "incorrect" not in fb.lower()

def test_wrong_option_is_flagged(driver):
    c = KuberChat(driver)
    c.enable_deep_think(); c.ask(config.QUESTION); c.answer_text()
    c.choose("savings")
    assert "incorrect" in c.feedback().lower()

def test_empty_question_sends_nothing(driver):
    c = KuberChat(driver)
    c.enable_deep_think()
    c._c(config.SEND_SEL).click()
    assert not driver.find_elements("css selector", config.BOT_MSG_SEL)

def test_deep_think_off_is_default_and_still_answers(driver):
    c = KuberChat(driver)
    assert not c.deep_think_on()
    c.ask(config.QUESTION)
    assert c.answer_text()
