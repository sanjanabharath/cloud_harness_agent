MAX_HISTORY = 20  # only send the last N messages to stay within the context window

def load_history(db, session_id: str) -> list[dict]:
    rows = db.execute(
        """
        SELECT role, content FROM (
            SELECT id, role, content FROM chat
            WHERE session_id = %s
            ORDER BY id DESC
            LIMIT %s
        ) recent
        ORDER BY id ASC
        """,
        (session_id, MAX_HISTORY),
    ).fetchall()
    return [{"role": role, "content": content} for role, content in rows]

def save_message(db, session_id: str, role: str, content: str):
    db.execute(
        "INSERT INTO chat (session_id, role, content) VALUES (%s, %s, %s)",
        (session_id, role, content),
    )
    db.commit()