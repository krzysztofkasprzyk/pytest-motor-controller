# motor class

class Motor():
    # constructor for Motor Class
    def __init__(self,power_kw,speed_rpm,is_running):
        self.power_kw = power_kw
        self.speed_rpm = speed_rpm
        self.is_running = is_running

    # methods
    def start(self):
        print("Engine Starting...")
        self.is_running = True

    def stop(self):
        print("Engine Stopped...")
        self.is_running = False
    @property
    def speed(self):
        return self.speed_rpm
    @speed.setter
    def speed(self,rpm):
        try:
            if self.is_running == True:
                self.speed_rpm = rpm
            else:
                raise Exception("is_running = False -> Turn on Engine")
        except Exception as e:
            print(f"Obsługa wyjątku zgłasza błąd: {e}")





    def __repr__(self):
        print(f"Motor({self.speed_rpm,self.power_kw})")

