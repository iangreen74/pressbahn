"""newsapi connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class NewsapiConnector(BaseConnector):
    name = "newsapi"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement newsapi pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement newsapi push")
