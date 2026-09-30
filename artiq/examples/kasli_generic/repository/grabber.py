from artiq.experiment import *


class Grabber(EnvExperiment):
    def build(self): 
        self.setattr_device("core")
        self.setattr_device("grabber0")
    
    @kernel 
    def run(self):
        self.core.break_realtime()
        delay(100*us) 
        # setup ROI boundaries 
        grabber0.setup_roi(0, 0, 0, 2, 2) 
        grabber0.setup_roi(1, 0, 0, 2048, 2048)
        # enable through bitwise mask 
        mask = 0b11 
        grabber0.gate_roi(mask)

        # trigger the camera
        
        # retrieves data from enabled ROIs 
        n = [0] * 2 
        grabber0.input_mu(n)
        # disable ROIs 
        self.core.break_realtime()
        grabber0.gate_roi(0)
