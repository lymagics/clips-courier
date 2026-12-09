from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

from src.domain.fault import Fault


class Footage(ABC):
    @abstractmethod
    def file(self) -> Path:
        pass


class InfoFootage(Footage):
    def __init__(self, info: dict[str, Any]):
        self.info = info

    def file(self) -> Path:
        if self.info.get("vcodec") == "none":
            raise Fault("The download has no video stream, only an audio track.")
        return Path(self.info["requested_downloads"][0]["filepath"])
