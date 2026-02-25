"""pitch_writer agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class Pitch_writerAgent(BaseAgent):
    name = "pitch_writer"
    prompt_file = "pitch_writer.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute pitch_writer agent task."""
        raise NotImplementedError("TODO: implement pitch_writer agent logic")
