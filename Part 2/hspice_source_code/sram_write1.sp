.
.GLOBAL vdd!
.TRAN 1e-12 1e-9 START=0.0
.TEMP 25.0
.OPTION
+    ARTIST=2
+    INGOLD=2
+    PARHIER=LOCAL
+    PSF=2
+    POST
.INCLUDE "/apps/FreePDK45/ncsu_basekit/models/hspice/hspice_nom.include"

.subckt _sub0 bl blb wl xl xn xp q qb

** General Syntax** 
** M<string> nd ng ns nb <model_id> w=<float> l=<float> ** 

*** 1st inverter *** 
** T1 ** 
m1 q qb 0 0 NMOS_VTL L=50e-9 W=720e-9 AD=28.35e-15 AS=28.35e-15 PD=480e-9 PS=480e-9 M=1
** T2 **
m3 q qb vdd! vdd! PMOS_VTL L=50e-9 W=90e-9 AD=9.45e-15 AS=9.45e-15 PD=300e-9 PS=300e-9 M=1

*** 2nd inverter ***
** T3 ** 
m0 qb q 0 0 NMOS_VTL L=50e-9 W=720e-9 AD=28.35e-15 AS=28.35e-15 PD=480e-9 PS=480e-9 M=1
** T4 **
m2 qb q vdd! vdd! PMOS_VTL L=50e-9 W=90e-9 AD=9.45e-15 AS=9.45e-15 PD=300e-9 PS=300e-9 M=1

*** Access Transistors ***
** T5 ** 
m4 q wl bl 0 NMOS_VTL L=50e-9 W=360e-9 AD=18.9e-15 AS=18.9e-15 PD=390e-9 PS=390e-9 M=1
** T6 ** 
m5 blb wl qb 0 NMOS_VTL L=50e-9 W=360e-9 AD=18.9e-15 AS=18.9e-15 PD=390e-9 PS=390e-9 M=1

*** XNOR MODE Transistors ***
m6 xl xn q 0 NMOS_VTL L=50e-9 W=180e-9 AD=18.9e-15 AS=18.9e-15 PD=390e-9 PS=390e-9 M=1
m7 xl xp qb vdd! PMOS_VTL L=50e-9 W=90e-9 AD=9.45e-15 AS=9.45e-15 PD=300e-9 PS=300e-9 M=1

.ends _sub0
** End of subcircuit definition.


xi0 bl blb wl xl xn xp q qb _sub0

***** WRITE 1 *****
** Cell starts at 0 (Q=0, QB=VDD). Write drivers hold BL=VDD, BLB=0.
** When WL turns on, QB is pulled to 0 and the cell flips (Q rises).
** XNOR mode off (XN=0, XP=VDD), so only the 6T path is active.
** No extra 1 pF caps on Q/QB, so the cell can flip within the word-line pulse.

v0 vdd! 0 DC=.90
** Word line: on from 100 ps to 600 ps
v1 wl 0 PULSE 0 .90 100e-12 10e-12 10e-12 500e-12 2e-9
v2 xn 0 DC=0.00
v3 xp 0 DC=0.90

** Write drivers
v5 bl 0 DC=0.90
v6 blb 0 DC=0.00

** Old data = 0
.ic v(q) = 0.00
.ic v(qb) = 0.90

** XNOR line (unused here)
.ic v(xl) = 0.00
c4 xl 0 1e-10

** Write delay: WL at 50% -> Q rises through 50%
.measure tran t_write TRIG v(wl) VAL=0.45 RISE=1 TARG v(q) VAL=0.45 RISE=1

.END
