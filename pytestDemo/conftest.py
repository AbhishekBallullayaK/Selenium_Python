#Define the fixtures that will be used across multiple test files in the pytestDemo directory.
import pytest


@pytest.fixture(scope="class")
def setup():
    print("I will be executing first")
    yield
    print("I will be executing last")

@pytest.fixture()
def dataLoad():
    print("I will be loading the data")
    return ["Rahul", "Shetty", "academy"]

@pytest.fixture(params=[("chrome", "Abhishek", "Allen"), ("firefox", "Vamshi"), ("edge", "Bertin")])
def crossbrowser(request):
    return request.param