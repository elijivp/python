#!/usr/bin/python

import numpy as np
import struct
import os

import subprocess

#value = subprocess.check_output(["df", "-H"])
value = subprocess.check_output(["df", "--block-size=1024", "--output=avail", "/"])

#value = subprocess.check_output(["df"], [" --block-size=1024 --output=avail /dev/ram1 | tail -n 1"])
#value = os.system("df --block-size=1024 --output=avail /dev/ram1 | tail -n 1")
#value = os.execl("/bin/bash", "df --block-size=1024 --output=avail /dev/ram1 | tail -n 1")

print ">>>",value,"<<<"
