from artiq.experiment import *
from scipy import signal
import numpy


class Voltage(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.setattr_device("fastino0")

    def prepare(self):
        self.voltages = [1.0, 2.0, 3.0, 4.0]

    @kernel
    def run(self):
        self.core.reset()
        self.core.break_realtime()
        self.fastino0.init()

        delay(1*ms)
        self.fastino0.set_group(0, self.voltages)


class TriangularWave(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.setattr_device("fastino0")

    def prepare(self):
        self.period = 0.1*s
        self.sample = 128
        t = numpy.linspace(0, 1, self.sample)
        self.voltages = 8*signal.sawtooth(2*numpy.pi*t, 0.5)
        self.interval = self.period/self.sample

    @kernel
    def run(self):
        self.core.reset()
        self.core.break_realtime()
        self.fastino0.init()

        delay(1*ms)

        counter = 0
        while True:
            self.fastino0.set_dac(0, self.voltages[counter])
            counter = (counter + 1) % self.sample
            delay(self.interval)


class FastinoCIC(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.setattr_device("fastino0")

    @kernel
    def run(self):
        ch = 0
        ch_mask = 1 << ch
        # All integer interpolation rates from 1 (2.55 MS/s)
        # to 1 << 16 (39 S/s) are supported.
        rate = 1 << 10
        # interpolation_rates = (2.55e6)/(rate)
        DACval = [0, 9]

        self.core.reset()
        self.fastino0.init()

        self.fastino0.set_continuous(ch_mask)
        delay(1 * ms)
        self.fastino0.stage_cic(rate)
        delay(1 * ms)
        self.fastino0.apply_cic(ch_mask)
        delay(1 * ms)

        for i in range(10):
            for v in DACval:
                self.fastino0.set_dac(ch, v)
                delay(2 * ms)
            delay(1 * ms)