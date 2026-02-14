import os
import json
import random
import subprocess
import time
import logging
from datetime import datetime
from pathlib import Path

STATE_FILE = "state.json"
SOURCE_FILE = "source/clean_code_parts.json"
PUBLISHED_DIR = "published"

# ---------------------------
# Logging Setup
# ---------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# ---------------------------
# State Management
# ---------------------------

def load_state():
    if not os.path.exists(STATE_FILE):
        return {
            "current_day": None,
            "daily_target": 0,
            "commits_done_today": 0,
            "last_part_committed": 0
        }
    with open(STATE_FILE, "r") as f:
        return json.load(f)


def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=4)


# ---------------------------
# Git
# ---------------------------

def git_commit(message):
    try:
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", message], check=True)
        logger.info(f"Commit successful: {message}")
    except subprocess.CalledProcessError:
        logger.error("Git command failed", exc_info=True)
        raise

def git_push():
    try:
        subprocess.run(["git", "push", "origin", "main"], check=True)
        logger.info("Push successful.")
    except subprocess.CalledProcessError:
        logger.error("Git push failed", exc_info=True)
        raise

# ---------------------------
# Dice
# ---------------------------

def roll_dice():
    return random.randint(1, 6)


# ---------------------------
# Load Parts
# ---------------------------

def load_parts():
    with open(SOURCE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# ---------------------------
# Main
# ---------------------------

def main():
    os.makedirs(PUBLISHED_DIR, exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")
    state = load_state()
    parts = load_parts()

    # New day logic
    if state["current_day"] != today:
        logger.info("New day detected. Rolling dice.")
        state["current_day"] = today
        state["daily_target"] = roll_dice()
        state["commits_done_today"] = 0
        save_state(state)

    if state["commits_done_today"] >= state["daily_target"]:
        logger.info("Daily target already completed.")
        return

    while state["commits_done_today"] < state["daily_target"]:

        global_index = state["last_part_committed"]

        if global_index >= len(parts):
            logger.info("All parts completed.")
            return

        part = parts[global_index]

        chapter_file = Path(PUBLISHED_DIR) / f"{part['chapter']}.md"

        # Append content
        with open(chapter_file, "a", encoding="utf-8") as f:
            f.write(f"\n\n## {part['section_title']}\n\n")
            f.write(part["content"])

        git_commit(part["commit_message"])

        state["last_part_committed"] += 1
        state["commits_done_today"] += 1
        save_state(state)

        logger.info(f"Committed part {part['part_number']}")

        if state["commits_done_today"] < state["daily_target"]:
            # delay = part.get("recommended_delay_minutes", 1) * 60
            delay = 1 * 60
            logger.info(f"Sleeping for {delay} seconds...")
            time.sleep(delay)
    git_push()
    logger.info("Daily target achieved.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        logger.critical("Fatal error occurred", exc_info=True)