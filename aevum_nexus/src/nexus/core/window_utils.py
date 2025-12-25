from datetime import datetime, timedelta, timezone
from typing import Tuple

class WindowUtils:
    """
    Standardizes time windows for health analysis to ensure 
    comparability between different data sources.
    """
    
    @staticmethod
    def get_last_n_days(n: int) -> Tuple[datetime, datetime]:
        """Returns UTC start and end for the last N days."""
        end = datetime.now(timezone.utc)
        start = (end - timedelta(days=n)).replace(hour=0, minute=0, second=0, microsecond=0)
        return start, end

    @staticmethod
    def get_sleep_window() -> Tuple[datetime, datetime]:
        """Returns the window for the most recent sleep cycle (Last 18 hours)."""
        end = datetime.now(timezone.utc)
        start = end - timedelta(hours=18)
        return start, end

    @staticmethod
    def get_iso_now() -> str:
        return datetime.now(timezone.utc).isoformat()