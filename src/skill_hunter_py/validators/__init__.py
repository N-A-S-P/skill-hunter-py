from abc import ABC, abstractmethod
from typing import Any

from skill_hunter_py.schemas import BaseSchema
from skill_hunter_py.schemas.errors import FieldErrors

class Validator[T: BaseSchema](ABC):
    @abstractmethod
    def validate(self, request: T, **kwargs: Any) -> FieldErrors:
        ...