from collections import deque
from typing import List, Dict, Any
from datetime import datetime
import threading

class HistoryRepository:
    """
    Thread-safe in-memory repository for storing calculation history.
    Stores the last N items.
    """
    def __init__(self, max_len: int = 50):
        self._history = deque(maxlen=max_len)
        self._lock = threading.Lock()

    def add(self, numbers: List[Any], result: str):
        """
        Adds a calculation result to history.
        """
        item = {
            "timestamp": datetime.now().isoformat(),
            "numbers": [str(n) for n in numbers],
            "result": result
        }
        with self._lock:
            self._history.appendleft(item)

    def get_recent(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Retrieves the most recent calculations.
        """
        with self._lock:
            return list(self._history)[:limit]

# Global instance
history_repo = HistoryRepository()
