import pytest

@pytest.mark.usefixtures("dataLoad")
class TestExample1:
    def test_edit(self, dataLoad):
        print(dataLoad[1])

    # def test_first2(self):
    #     print("I will be executing all the steps2")
    #
    # def test_first3(self):
    #     print("I will be executing all the steps3")