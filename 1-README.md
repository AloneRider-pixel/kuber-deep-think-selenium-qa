# Kuber.AI Deep Think Mode QnA - Selenium (Python) automation

Stack: Python 3.10, Selenium 4 (Selenium Manager fetches the driver), pytest, Chrome. (Employer mail of Nov 28 2:04 PM allows any stack, asks to state it and how to run.)

## Run
```
pip install -r requirements.txt
pytest -v                      # runs against the bundled mock app (framework check)
KUBER_URL="<kuber web chat url>" HEADLESS=0 pytest -v   # real target
```
Selectors, question and the option judged correct are env-configurable in `config.py`
(`DEEP_TOGGLE_SEL`, `INPUT_SEL`, `SEND_SEL`, `BOT_MSG_SEL`, `OPTION_SEL`, `FEEDBACK_SEL`, `QUESTION`, `CORRECT_OPTION_HINT`).

## What it covers
1. Deep Think toggle can be enabled. 2. End to end: enable, ask, answer appears, pick the correct option by judgement (`CORRECT_OPTION_HINT`), feedback says correct. 3. Wrong option is flagged. 4. Empty question sends nothing. 5. Default (toggle off) still answers.
Failures save a screenshot to `logs/`. Layout is flat: tests, page object and mock page sit in the repo root.

## Honest limitations
- The included run (`run1_mock.log`) is against a local MOCK page, not Kuber.ai. It proves the framework works, not that Kuber.ai passes.
- Real Kuber.ai markup was not available to me, so default selectors are for the mock; set the env vars to match the real page (inspect with DevTools).
- Deep Think availability may be in the mobile app only; if so, port the page object to Appium.
