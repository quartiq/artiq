from artiq.experiment import *


class MirnyEnv(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.setattr_device("mirny0_cpld")
        self.setattr_device("mirny0_ch0")

    @kernel
    def init_mirny(self):
        self.core.reset()
        self.mirny0_cpld.init()
        self.mirny0_ch0.init()
        self.mirny0_ch0.set_frequency(1*GHz)
        self.mirny0_ch0.set_att(12*dB)
        self.mirny0_ch0.sw.on()

class AlmaznyEnv(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.setattr_device("mirny0_cpld")
        self.setattr_device("mirny0_ch0")
        self.setattr_device("mirny0_almazny0")

    @kernel 
    def init_almazny(self): 
        self.core.reset()
        self.mirny0_cpld.init()
        self.mirny0_ch0.init()
        self.mirny0_ch0.set_frequency(4*GHz)
        self.mirny0_almazny0.set(12*dB, true, true)


class PowerControl(MirnyEnv):
    @kernel
    def run(self):
        self.core.reset()
        self.init_mirny()

        # Run other code here
        delay(5*s)
        self.mirny0_ch0.set_output_power_mu(0)
        print(self.mirny0_ch0.output_power_mu())


class ToggleSwitch(MirnyEnv):
    @kernel
    def run(self):
        self.core.reset()
        self.init_mirny()

        delay_mu(8)
        self.mirny0_ch0.sw.off()
        delay(1*s)

        while True:
            self.mirny0_ch0.sw.pulse(100*us)
            delay(900*us)
