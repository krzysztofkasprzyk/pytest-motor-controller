# Motor Controller · Python Test Automation

How does a simulated motor respond to a start command, a speed change or a stop? This Python exercise separates the motor state from the controller commands and tests them together without physical hardware.

**Technology stack** · Python, pytest, fixtures, parameterized tests

## How it works

Each test receives a newly started motor and a controller. The test issues a command and checks the resulting state. Parameterization repeats the speed ramp with different targets and increments so one test covers several input combinations.

## Run the motor tests

From the repository root, in a Python virtual environment, run

```bash
python -m pip install pytest
cd Car_Test_Framework
python -m pytest -q tests/test_motor.py
```

## Read the code

- [Motor](Car_Test_Framework/motor.py) holds power, speed in RPM and running state.
- [Controller](Car_Test_Framework/Controller.py) implements speed ramps and an emergency stop.
- [Test suite](Car_Test_Framework/tests/test_motor.py) starts a fresh motor in a fixture and exercises three target and step combinations.

The separate [average exercise](tests/test_my_code.py) imports from `code` even though the function lives in [my_code.py](my_code.py). Run the motor suite from the directory above to isolate it.
