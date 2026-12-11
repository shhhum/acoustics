# Cross-check: what drive voltage does the 00 Simulator apply for a given inputPower?
# Copy of vent2.sim (lumped vented model) evaluated at REF (350 L, Fb 29) at 39.15 Hz, no HPF effect at 39 Hz (22 Hz BW4 ~ -0.3 dB)
import sys, math
sys.path.insert(0,'/private/tmp/claude-501/s/233873943112/scratchpad')
from vent2 import sim
for V in (90.0, 91.35, 98.6):
    s,x=sim('21SW152-4',350,29,39.15,V,Ql=7)
    print(f"V={V:6.2f}  SPL={s:6.2f} dB  x_rms={x*1e3:5.2f} mm  x_pk={x*1e3*math.sqrt(2):5.2f} mm")
