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

** input 1, prestored weight 11
** RBL discharge proportional to input*(2*W[1] + W[0])

** M8T
xi0 bl1 blb1 wl 0 xn xp q1 qb1 _sub0
** L8T
xi1 bl2 blb2 wl 0 xn xp q2 qb2 _sub0

** RP
mn2_m rbl rwl m_int 0 NMOS_VTL L=50e-9 W=360e-9 M=1
mn1_m m_int q1 0 0 NMOS_VTL L=50e-9 W=360e-9 M=1
mn2_l rbl rwl l_int 0 NMOS_VTL L=50e-9 W=180e-9 M=1
mn1_l l_int q2 0 0 NMOS_VTL L=50e-9 W=180e-9 M=1

v0 vdd! 0 DC=.90

** xnor unused
v2 xn 0 DC=0.00
v3 xp 0 DC=0.90

** idle, wl off
v_wl wl 0 DC=0.00

v_bl1 bl1 0 DC=0.90
v_blb1 blb1 0 DC=0.90
v_bl2 bl2 0 DC=0.90
v_blb2 blb2 0 DC=0.90

** rwl active from 100p to 600p
v_rwl rwl 0 PULSE 0 .90 100e-12 10e-12 10e-12 500e-12 2e-9

** init conditions (11)
.ic v(q1) = 0.90
.ic v(qb1) = 0.00
.ic v(q2) = 0.90
.ic v(qb2) = 0.00

** precharge rbl
.ic v(rbl) = 0.90
crbl rbl 0 1e-12

** Measurements
.measure tran pwr AVG p(v0)
.measure tran v_init FIND v(rbl) AT=100e-12
.measure tran v_end FIND v(rbl) AT=600e-12
.measure tran dv PARAM='v_init-v_end'
.measure tran dly TRIG v(rwl) VAL=0.45 RISE=1 TARG v(rbl) VAL='0.5*(v_init+v_end)' FALL=1

.END
