# Motor controller tests with pytest

How does a simulated motor respond to a start command, a speed change or a stop? This Python exercise separates the motor state from the controller commands and tests them together without physical hardware.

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

The separate [top-level tests](tests/) cover Python exercises in [my_code.py](my_code.py).
