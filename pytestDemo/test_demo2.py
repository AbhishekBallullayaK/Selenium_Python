#pytest file name should start with test_ or end with _test.py
#pytest function name should start with test_
#any code should be wrapped in functions only
import pytest

@pytest.mark.skip
def test_first():
    msg = "Hello"
    assert msg == "Hel", "Test failed because the message does not match"

@pytest.mark.smoke
def test_secondhdfccreditcard():
    a=4
    b=6
    assert a+2==b, "Test failed because the sum does not match"
    print("This is my second test case")


def test_crossbrowser(crossbrowser):
    print(crossbrowser[1])