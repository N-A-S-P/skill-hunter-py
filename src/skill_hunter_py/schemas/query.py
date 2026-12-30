from pydantic import Field, computed_field

from skill_hunter_py.schemas import BaseSchema


class QueryParams(BaseSchema):
    page_number: int = Field(default=1, ge=1)
    page_size: int = Field(default=25)
    sort_by: list[str] = Field(default_factory=list)

    @property
    def offset(self)->int:
        return (self.page_number-1) * self.page_size

class PagedResponse[T](BaseSchema):
    rows: list[T]
    page_number: int
    page_size: int
    total_rows: int

    @computed_field
    @property
    def total_pages(self) -> int:
        pages = self.total_rows // self.page_size
        if self.total_rows % self.page_size != 0:
            pages += 1
        return pages