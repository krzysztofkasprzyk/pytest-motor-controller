import pytest
from code import avg

def test_avg():
    assert avg(10,20,30,40,50,60) == (210/6)