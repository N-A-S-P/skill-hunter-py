from assertpy import assert_that
from fastapi import HTTPException, status


def assert_exception(
        ex: HTTPException, key: str, *msgs: str
    ):
    assert_that(ex.status_code).is_equal_to(
        status.HTTP_422_UNPROCESSABLE_CONTENT
    )

    assert_that(ex.detail[key]).contains(*msgs)