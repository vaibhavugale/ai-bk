class BaseServices:
    def get(self, session, id):
        """Fetch a single record by its primary key using a read/replica session."""
        return session.get(self.model, id)
