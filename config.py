"""All environment-specific values live here. Override with env vars.
For the real Kuber.ai web chat set KUBER_URL and (if the markup differs) the *_SEL vars."""
import os
BASE_URL = os.getenv("KUBER_URL", "")          # empty -> local mock app
HEADLESS = os.getenv("HEADLESS", "1") == "1"
TIMEOUT = int(os.getenv("TIMEOUT", "30"))
QUESTION = os.getenv("QUESTION", "How should I plan investing for a 10-year goal?")
# Substring of the option judged correct (judgement call, documented in README).
CORRECT_OPTION_HINT = os.getenv("CORRECT_OPTION_HINT", "Diversified")
DEEP_TOGGLE_SEL = os.getenv("DEEP_TOGGLE_SEL", "[data-testid='deep-think-toggle']")
INPUT_SEL = os.getenv("INPUT_SEL", "[data-testid='chat-input']")
SEND_SEL = os.getenv("SEND_SEL", "[data-testid='send']")
BOT_MSG_SEL = os.getenv("BOT_MSG_SEL", "[data-testid='bot-msg']")
OPTION_SEL = os.getenv("OPTION_SEL", "[data-testid='quiz-option']")
FEEDBACK_SEL = os.getenv("FEEDBACK_SEL", "[data-testid='feedback']")
