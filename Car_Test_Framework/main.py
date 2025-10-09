from motor import Motor
from Controller import Controller

V8 = Motor(100,4000,False)
Sterownik_V8 = Controller()

V8.start()
Sterownik_V8.ramp_up(V8,target_speed=7600,step=100)
Sterownik_V8.emergency_stop(V8)