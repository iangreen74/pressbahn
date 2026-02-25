"""media_scanner agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class Media_scannerAgent(BaseAgent):
    name = "media_scanner"
    prompt_file = "media_scanner.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute media_scanner agent task."""
        raise NotImplementedError("TODO: implement media_scanner agent logic")
