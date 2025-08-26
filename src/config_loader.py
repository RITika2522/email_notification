import os
import json
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Load config.json
config_path = Path(__file__).parent.parent / "config" / "config.json"
with open(config_path, "r") as f:
    raw_config = f.read()

# Replace placeholders (${VAR}) with real env values
for key, value in os.environ.items():
    raw_config = raw_config.replace(f"${{{key}}}", value)

config = json.loads(raw_config)
