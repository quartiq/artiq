from artiq.experiment import *


class Phaser(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.setattr_device("phaser0")

    @kernel
    def set_phaser0_frequencies(self):
        self.core.break_realtime()
        self.phaser0.init()
        delay(1*ms)

        duc = 10*MHz
        osc = [i*1*MHz for i in range(5)]

        self.phaser0.channel[0].set_duc_frequency(duc)
        self.phaser0.channel[1].set_duc_frequency(-duc)

        for ch in range(2):
            self.phaser0.channel[ch].set_duc_cfg()
            self.phaser0.channel[ch].set_att(6*dB)
        self.phaser0.duc_stb()
        delay(1*ms)

        for i in range(len(osc)):
            self.phaser0.channel[0].oscillator[i].set_frequency(osc[i])
            self.phaser0.channel[0].oscillator[i].set_amplitude_phase(.2)
            self.phaser0.channel[1].oscillator[i].set_frequency(-osc[i])
            self.phaser0.channel[1].oscillator[i].set_amplitude_phase(.2)
            delay(1*ms)


    @kernel
    def set_phaser0_with_miqro(self):
        self.core.break_realtime()
        self.phaser0.init()
        delay(1*ms)

        duc = 10*MHz
        osc = [i*1*MHz for i in range(5)]

        for ch in range(2):
            self.phaser0.channel[ch].set_att(6*dB)
            self.phaser0.channel[ch].set_duc_cfg()

        for i in range(len(osc)):
            self.phaser0.channel[0].miqro.set_profile(i, profile=1,
                frequency=(duc + osc[i]), amplitude=1./len(osc))
            delay(1*ms)
            self.phaser0.channel[1].miqro.set_profile(i, profile=1,
                frequency=-(duc + osc[i]), amplitude=1./len(osc))
            delay(1*ms)

        for ch in range(2):
            self.phaser0.channel[ch].miqro.set_window(
                start=0x000, iq=[[1., 0.]], order=0, tail=0)
            self.phaser0.channel[ch].miqro.pulse(
                window=0x000, profiles=[1 for _ in range(len(osc))])
            delay(1*ms)