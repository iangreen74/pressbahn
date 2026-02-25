"""social_monitor connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class Social_monitorConnector(BaseConnector):
    name = "social_monitor"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement social_monitor pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement social_monitor push")
