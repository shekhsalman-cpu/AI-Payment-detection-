import pytest
from src.risk_score import *

@pytest.mark.parametrize("s,l", [(0,"LOW"),(29,"LOW"),(30,"MEDIUM"),(69,"MEDIUM"),(70,"HIGH"),(99,"HIGH"),(100,"HIGH")])
def test_bands(s, l):
    assert get_risk_level(s)[0] == l

@pytest.mark.parametrize("bad", [-1, 101, None, "abc"])
def test_invalid(bad):
    with pytest.raises(ValueError):
        get_risk_level(bad)
