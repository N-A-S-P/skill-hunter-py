class FieldErrors:
    def __init__(self) -> None:
        self.__errs: dict[str, list[str]] = {}

    def add(self, field: str, message: str) -> None:
        msgs = self.__errs.setdefault(field, [])
        
        if message not in msgs:
            msgs.append(message)
    
    def to_dict(self) -> dict[str, list[str]]:
        return {
            field: msgs.copy()
            for field, msgs in self.__errs.items()
        }

    def __bool__(self) -> bool:
        return bool(self.__errs)