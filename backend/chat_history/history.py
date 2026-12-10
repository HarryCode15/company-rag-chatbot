
from pathlib import Path
from datetime import datetime
import uuid

BASE_DIR = Path(__file__).resolve().parent.parent
HISTORY_DIR = BASE_DIR / "chat_history"

HISTORY_DIR.mkdir(parents=True, exist_ok=True)


def create_conversation():

    conversation_id = str(uuid.uuid4())

    file_path = HISTORY_DIR / f"{conversation_id}.md"

    content = f"""# Conversation

**Conversation ID:** {conversation_id}

**Created:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

---

"""

    file_path.write_text(content, encoding="utf-8")

    return conversation_id


def save_message(conversation_id, question, answer, sources=None):

    file_path = HISTORY_DIR / f"{conversation_id}.md"

    if not file_path.exists():
        raise ValueError("Conversation not found")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    content = f"""
## User
**Time:** {timestamp}

{question}

## Assistant
**Time:** {timestamp}

{answer}

"""

    if sources:
        content += "\n**Sources:**\n"
        for source in sources:
            content += f"- {source['filename']}\n"

    content += "\n---\n"

    with file_path.open("a", encoding="utf-8") as file:
        file.write(content)
