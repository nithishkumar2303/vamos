import uuid


class SessionStorage:

    def __init__(self):
        self.sessions = {}

    def create_session(self, candidate):
        session_id = str(uuid.uuid4())

        self.sessions[session_id] = {
            "candidate": candidate,
            "question_number": 1,
            "history": []
        }

        return session_id

    def get_session(self, session_id):
        return self.sessions.get(session_id)

    def update_session(self, session_id, session):
        self.sessions[session_id] = session

    def delete_session(self, session_id):
        self.sessions.pop(session_id, None)


session_storage = SessionStorage()