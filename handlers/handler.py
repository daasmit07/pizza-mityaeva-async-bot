from abc import ABC, abstractmethod
from enum import Enum, auto

class HandlerStatus(Enum):
    CONTINUE = auto()
    STOP = auto()

class Handler(ABC):

    @abstractmethod
    def can_handle(self, update, state) -> bool:
        pass

    @abstractmethod
    async def handle(
        self,
        update,
        state,
        messenger,
        storage
    ) -> HandlerStatus:
        pass