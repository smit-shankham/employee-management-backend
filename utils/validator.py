"""Response template validator."""

import json
from pathlib import Path
from typing import Dict, Optional


BASE_DIR: Path = Path(__file__).resolve().parent.parent
SUCCESS_FILE: Path = BASE_DIR / "data" / "success.json"
ERROR_FILE: Path = BASE_DIR / "data" / "error.json"


class ResponseValidator:
    """Loads response templates."""

    def __init__(self) -> None:
        self.success_templates: Dict[str, dict] = self._load_file(SUCCESS_FILE)
        self.error_templates: Dict[str, dict] = self._load_file(ERROR_FILE)

    @staticmethod
    def _load_file(file_path: Path) -> Dict[str, dict]:
        """Load JSON template file."""
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}

    def success(self, key: str) -> Optional[dict]:
        """Get success template."""
        return self.success_templates.get(key)

    def error(self, key: str) -> Optional[dict]:
        """Get error template."""
        return self.error_templates.get(key)


validator: ResponseValidator = ResponseValidator()
