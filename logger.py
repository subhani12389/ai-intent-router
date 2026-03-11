import json
from datetime import datetime

LOG_FILE = "route_log.jsonl"

def log_route(intent, confidence, message, response):

    entry = {
        "timestamp": str(datetime.now()),
        "intent": intent,
        "confidence": confidence,
        "user_message": message,
        "final_response": response
    }

    with open(LOG_FILE,"a") as f:
        f.write(json.dumps(entry) + "\n")