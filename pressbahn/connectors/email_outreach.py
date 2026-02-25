"""email_outreach connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class Email_outreachConnector(BaseConnector):
    name = "email_outreach"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement email_outreach pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement email_outreach push")
