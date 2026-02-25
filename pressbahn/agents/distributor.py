"""distributor agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class DistributorAgent(BaseAgent):
    name = "distributor"
    prompt_file = "distributor.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute distributor agent task."""
        raise NotImplementedError("TODO: implement distributor agent logic")
