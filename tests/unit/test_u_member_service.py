import pytest


@pytest.mark.unit
def test_register_new_member(ms):

    name = "Helen"

    ms.register_new_member(name)

    assert ms.is_registered(name)

@pytest.mark.unit
def test_is_registered__not_registered(ms):

    name = "Dave"

    assert ms.is_registered(name) == False
