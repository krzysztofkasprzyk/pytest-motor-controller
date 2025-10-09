from motor import Motor


class Controller:
    def __init__(self):
        print("Init of ", Controller.__name__)

    def ramp_up(self,Motor,target_speed, step):
        if Motor.is_running == True:
            for i in range(0, target_speed, step):
                Motor.speed=i
            print(f"Engine have {Motor.speed} RPM")

    def emergency_stop(self,Motor):
        Motor.speed=0
        Motor.stop()


