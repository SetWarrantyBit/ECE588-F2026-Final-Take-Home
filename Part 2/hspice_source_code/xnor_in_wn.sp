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

v0 vdd! 0 DC=.90
v1 wl 0 PULSE 0 .90 0 0 0 500e-12 1e-9

** Inputs/Activations = -1
v2 xn 0 DC=0.00
v3 xp 0 DC=0.00

** Weights = -1
.ic v(q) = 0.00
.ic v(qb) = 0.90

** Output 
.ic v(xl) = 0.00

c0 q 0 1e-12
c1 qb 0 1e-12
c2 bl 0 1e-12
c3 blb 0 1e-12
c4 xl 0 1e-10

** Reference Signal 
v4 re 0 PULSE 0 .70 0 0 0 500e-12 1e-9

** Measuring the Power ** 
.measure power avg p(v0)
.measure tran v_init FIND v(xl) AT=0
.measure tran v_end FIND v(xl) AT=1e-9
.measure tran dly TRIG AT=0 TARG v(xl) VAL='0.5*(v_init+v_end)' CROSS=1
.measure tran dv PARAM='v_end-v_init'

.END

