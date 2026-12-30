from unittest.mock import MagicMock

import pytest

from skill_hunter_py.repository import SkillHunterSession


@pytest.fixture
def db():
    return MagicMock(spec=SkillHunterSession)