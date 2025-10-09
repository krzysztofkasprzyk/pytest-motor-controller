import pytest
from motor import Motor
from Controller import Controller


@pytest.fixture()
def initialization_engine():
    TestEngine=Motor(100,10000,False)
    TestEngineController = Controller()
    TestEngine.start()

    return TestEngine,TestEngineController


def test_motor_start_stop(initialization_engine):
    engine,controller = initialization_engine
    assert engine.is_running == True
    engine.stop()
    assert engine.is_running == False

def test_changes_speed(initialization_engine):
    engine, controller = initialization_engine
    engine.speed = 1000
    assert engine.speed_rpm != 10000


@pytest.mark.parametrize(
    "target,step",
    [
        (1000,10),
        (10000,5),
        (200,2)
    ]
)

def test_increment_speed_step_by_step(initialization_engine,target,step):
    engine, controller = initialization_engine
    controller.ramp_up(engine,target_speed=target,step=step)


# import unittest
#
#
# class MyTestCase(unittest.TestCase):
#     def test_something(self):
#         self.assertEqual(True, False)  # add assertion here
#
#
# if __name__ == '__main__':
#     unittest.main()
