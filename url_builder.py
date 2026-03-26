from typing import Optional

from config import BASE_URL
from state_encoder import StateEncoder


class AlertLinkBuilder:
    """
    Builds full alert URL from state dict (e.g. {"a-aid": "181820"}).
    """
    def __init__(self, base_url: str = BASE_URL, encoder: Optional[StateEncoder] = None):
        self._base_url = base_url.rstrip("/")
        self._encoder = encoder or StateEncoder()

    def build_url(self, state: dict) -> str:
        encoded = self._encoder.encode(state)
        url = f"{self._base_url}/alerts?state={encoded}"
        return url

    def build_url_for_alert(self, alert_id: int) -> str:
        state = {"a-aid": str(alert_id)}
        return self.build_url(state)
