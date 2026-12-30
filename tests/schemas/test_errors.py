from assertpy import assert_that

from skill_hunter_py.schemas.errors import FieldErrors


class TestFieldErrors:
    def test_should_initialize_empty(self):
        sut = FieldErrors()

        assert_that(sut.to_dict()).is_empty()

    def test_should_add_error(self):
        sut = FieldErrors()
        sut.add("title", "First error")

        assert_that(sut.to_dict()).is_equal_to({
            "title": ["First error"]
        })

    def test_should_accumulate_errors_for_same_field(self):
        sut = FieldErrors()
        sut.add("title", "First error")
        sut.add("title", "Second error")

        assert_that(sut.to_dict()).is_equal_to({
            "title": ["First error", "Second error"]
        })

    def test_should_keep_errors_for_different_fields(self):
        sut = FieldErrors()
        sut.add("title", "First error")
        sut.add("companies", "Second error")

        assert_that(sut.to_dict()).is_equal_to({
            "title": ["First error"],
            "companies": ["Second error"]
        })

    def test_should_prevent_duplicate_messages(self):
        sut = FieldErrors()
        sut.add("title", "First error")
        sut.add("title", "First error")

        assert_that(sut.to_dict()).is_equal_to({
            "title": ["First error"]
        })

    def test_should_allow_same_message_for_different_fields(self):
        sut = FieldErrors()
        sut.add("title", "Required")
        sut.add("companies", "Required")

        assert_that(sut.to_dict()).is_equal_to({
            "title": ["Required"],
            "companies": ["Required"]
        })

    def test_should_be_false_when_empty(self):
        sut = FieldErrors()

        assert_that(bool(sut)).is_false()

    def test_should_be_true_when_not_empty(self):
        sut = FieldErrors()
        sut.add("title", "First error")

        assert_that(bool(sut)).is_true()

    def test_should_return_defensive_copy(self):
        sut = FieldErrors()
        sut.add("title", "First error")

        result = sut.to_dict()
        result["title"].append("Second error")
        result["companies"] = ["Another error"]

        assert_that(sut.to_dict()).is_equal_to({
            "title": ["First error"]
        })