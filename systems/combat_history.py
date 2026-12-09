class CombatHistory:
    """
    Stores combat events using a Stack (LIFO).
    """

    def __init__(self):
        self.history = []

    def add_event(self, event):
        """Push a new event onto the stack."""
        self.history.append(event)

    def get_recent_events(self, limit=3):
        """Return the most recent events, newest first."""
        return self.history[-limit:][::-1]

    def get_history(self):
        """Return the complete history, newest first."""
        return self.history[::-1]

    def pop_event(self):
        """Remove and return the newest event."""
        if self.history:
            return self.history.pop()
        return None

    def clear_history(self):
        """Clear all combat events."""
        self.history.clear()
