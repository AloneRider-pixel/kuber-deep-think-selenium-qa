# Kuber.AI test automation (Python, Selenium, pytest)

Stack: Python 3.10, Selenium 4 (Selenium Manager fetches the driver), pytest, Chrome. The employer's Nov 28 2:04 PM note allows any stack.

## Run
```
pip install -r requirements.txt
pytest test_live_kuber_demo.py -v     # live checks on the PUBLIC Kuber.AI demo at simplifymoney.in (no sign-in, no transactions)
pytest test_deep_think_qna.py -v      # Deep Think QnA suite, runs on the bundled mock page by default
KUBER_URL="<chat url>" HEADLESS=0 pytest test_deep_think_qna.py -v   # point it at a real chat page
```
Selectors, question and the option judged correct are env-configurable in `config.py`.

## Suites
1. `test_live_kuber_demo.py` (6 tests, passed twice, see `run2_live_public_demo.log`). Opens https://www.simplifymoney.in/, clicks each of the 4 Kuber.AI prompt chips and checks the reply: gold order (Rs 485.44 + 3% GST Rs 14.56 = Rs 500, 7-day sale lock and "not regulated by SEBI" shown, Confirm & pay is never clicked), food spend breakdown adds up, tax regime difference is consistent, emergency-fund months are consistent, one chip active at a time. The page is a marketing illustration with sample data.
2. `test_deep_think_qna.py` (5 tests, `run1_mock.log`). Toggle, ask, pick the correct option, wrong option flagged, empty input, default mode. **Passed on a local mock page only.** Deep Think Mode is an in-app feature (Play Store release notes) and is not on the public site, so it is not verified against the real product. Next step: port the page object to Appium and run it on a test account.

## Also here
`Simplify_Money_QA_TestCases.pdf`: risk-based test cases for buy, sell, gift and SIP (results left TBD, no bugs claimed), plus the live checks above. `make_pdf.py` regenerates it.

## Limitations
The buy/sell/gift/SIP flows were not executed with real money, so no defects are reported for them.
