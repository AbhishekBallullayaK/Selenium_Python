import pytest

@pytest.mark.usefixtures("setup")
class TestExample:
    def test_first1(self):
        print("I will be executing all the steps1")

    def test_first2(self):
        print("I will be executing all the steps2")

    def test_first3(self):
        print("I will be executing all the steps3")