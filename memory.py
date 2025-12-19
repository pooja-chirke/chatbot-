"""
memory.py
-----------
Simple in-memory chat history manager
Supports multiple users via session_id
"""

from collections import defaultdict
from datetime import datetime

# ===============================
# IN-MEMORY STORAGE
# ===============================
# Structure:
# {
#   session_id: [
#       {"role": "user", "message": "...", "time": "..."},
#       {"role": "bot",  "message": "...", "time": "..."}
#   ]
# }
chat_memory = defaultdict(list)

# ===============================
# ADD MESSAGE TO MEMORY
# ===============================
def add_message(session_id: str, role: str, message: str):
    chat_memory[session_id].append({
        "role": role,
        "message": message,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


# ===============================
# GET CHAT HISTORY
# ===============================
def get_history(session_id: str, limit: int = 10):
    """
    Returns last `limit` messages for a session
    """
    return chat_memory.get(session_id, [])[-limit:]


# ===============================
# CLEAR SESSION MEMORY
# ===============================
def clear_history(session_id: str):
    if session_id in chat_memory:
        del chat_memory[session_id]


# ===============================
# FORMAT HISTORY FOR LLM / RAG
# ===============================
def format_history(session_id: str, limit: int = 6) -> str:
    """
    Convert chat history to plain text context
    Useful for LLM prompting
    """
    history = get_history(session_id, limit)

    formatted = []
    for msg in history:
        prefix = "User" if msg["role"] == "user" else "Assistant"
        formatted.append(f"{prefix}: {msg['message']}")

    return "\n".join(formatted)


# ===============================
# LOCAL TEST
# ===============================
if __name__ == "__main__":
    sid = "test_user"

    add_message(sid, "user", "What is Data Science?")
    add_message(sid, "bot", "Data Science involves data analysis and ML.")
    add_message(sid, "user", "What skills are needed?")

    print("---- Chat History ----")
    print(format_history(sid))
