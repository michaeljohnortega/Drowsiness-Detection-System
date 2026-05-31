import os
import time
from sys import platform

class alert:
    def __init__(self):
        self.active = False
        self.has_beeped = False

    def start(self):
        self.active = True
        self.has_beeped = False

    def stop(self):
        self.active = False

    def beep(self):
        os.system("afplay /System/Library/Sounds/Ping.aiff")

    def update(self):
        if not self.active:
            return

        if not self.has_beeped:
            self.beep()
            self.has_beeped = True