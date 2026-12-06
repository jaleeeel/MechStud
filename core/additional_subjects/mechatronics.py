import sympy as sp

from ._helpers import make_example


Vout, Vin, R1, R2, duty, nbits, Vref, resolution, counts, theta, pulses, time, ppr, rpm, tau, R, C, P, I, sensitivity, V1, V2, T1, T2, steps, angle = sp.symbols(
    "V_out V_in R_1 R_2 duty n_bits V_ref resolution counts theta pulses time ppr rpm tau R C P I sensitivity V_1 V_2 T_1 T_2 steps angle"
)
fs, fmax = sp.symbols("f_s f_max")

EXAMPLES = [
    make_example("A 12 V supply uses a divider with R₁ = 8 kΩ and R₂ = 4 kΩ. Find output across R₂.", sp.Eq(Vout,Vin*R2/(R1+R2)), Vout, [(Vin,12,"V"),(R1,8000,"ohm"),(R2,4000,"ohm")], "volt"),
    make_example("A 24 V motor is driven at 35% PWM duty. Find ideal average armature voltage.", sp.Eq(Vout,duty*Vin), Vout, [(duty,0.35,"dimensionless"),(Vin,24,"V")], "volt"),
    make_example("An 8-bit ADC has a 5 V reference. Find voltage per quantization step using 2ⁿ levels.", sp.Eq(resolution,Vref/(2**nbits)), resolution, [(Vref,5,"V"),(nbits,8,"dimensionless")], "volt"),
    make_example("A 1,024-count/revolution encoder rotates through one count. Find angular resolution.", sp.Eq(theta,2*sp.pi/counts), theta, [(counts,1024,"dimensionless")], "radian"),
    make_example("An encoder produces 600 pulses in 2 s and has 100 pulses/revolution. Find shaft speed.", sp.Eq(rpm,pulses*60/(time*ppr)), rpm, [(pulses,600,"dimensionless"),(time,2,"s"),(ppr,100,"pulse/revolution")], "revolution / minute"),
    make_example("An RC circuit has R = 47 kΩ and C = 100 μF. Find time constant.", sp.Eq(tau,R*C), tau, [(R,47000,"ohm"),(C,100e-6,"F")], "second"),
    make_example("A device draws 2 A from a 12 V supply. Find electrical input power.", sp.Eq(P,Vin*I), P, [(Vin,12,"V"),(I,2,"A")], "watt"),
    make_example("A sensor output changes from 0.5 V to 2.5 V as temperature changes from 20°C to 100°C. Find sensitivity.", sp.Eq(sensitivity,(V2-V1)/(T2-T1)), sensitivity, [(V2,2.5,"V"),(V1,0.5,"V"),(T2,100,"degree_Celsius"),(T1,20,"degree_Celsius")], "volt / kelvin"),
    make_example("A sensor signal contains a 2 kHz maximum frequency. Find minimum Nyquist sampling rate.", sp.Eq(fs,2*fmax), fs, [(fmax,2000,"hertz")], "hertz"),
    make_example("A stepper motor moves 200 steps/revolution with a 1.8° step angle. Find angular motion for 50 steps.", sp.Eq(theta,steps*angle), theta, [(steps,50,"dimensionless"),(angle,sp.pi/100,"radian")], "radian"),
]
