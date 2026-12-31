class Database:
    """Simple in-memory database for demonstration."""

    def __init__(self):
        self.sessions = {}

    def get_session(self, session_id: str):
        return self.sessions.get(session_id)

    def create_session(self, session_id: str, data: dict):
        self.sessions[session_id] = data
        return data