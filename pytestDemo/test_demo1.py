#pytest file name should start with test_ or end with _test.py
#pytest function name should start with test_
#any code should be wrapped in functions only
import pytest

@pytest.mark.smoke
def test_first(setup):
    print("This is my first test case")

@pytest.mark.xfail
def test_secondicicicreditcard():
    print("This is my second test case")
    assert 1==2, "Test failed because the values do not match"