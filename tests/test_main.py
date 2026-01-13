from cli_tool.main import do_greet, do_add


def test_greet_simple():
    assert do_greet("Alice") == "Hello, Alice!"


def test_greet_caps():
    assert do_greet("Bob", caps=True) == "HELLO, BOB!"


def test_add_numbers():
    assert do_add([1, 2, 3.5]) == 6.5
