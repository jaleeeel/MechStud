import sympy as sp

from ._helpers import make_example


F, p, A, v, Q, power, Pinput, eta, displacement, rpm, stroke, time, p1, p2, V1, V2, f, L, D, velocity, rho, head_loss = sp.symbols(
    "F p A v Q power P_input eta displacement rpm stroke time p_1 p_2 V_1 V_2 f L D velocity rho h_loss"
)

EXAMPLES = [
    make_example("A hydraulic cylinder has piston area 0.003 m² and pressure 8 MPa. Find ideal extension force.", sp.Eq(F,p*A), F, [(p,8e6,"Pa"),(A,0.003,"m²")], "newton"),
    make_example("A hydraulic actuator receives 12 L/min through a 20 cm² piston. Find extension speed.", sp.Eq(v,Q/A), v, [(Q,12e-3/60,"m³/s"),(A,20e-4,"m²")], "meter / second"),
    make_example("A hydraulic line carries 30 L/min at a pressure drop of 5 MPa. Find hydraulic power lost.", sp.Eq(power,p*Q), power, [(p,5e6,"Pa"),(Q,30e-3/60,"m³/s")], "watt"),
    make_example("A pump delivers 20 L/min at 10 MPa and is 80% efficient. Find required input power.", sp.Eq(power,p*Q/eta), power, [(p,10e6,"Pa"),(Q,20e-3/60,"m³/s"),(eta,0.8,"dimensionless")], "watt"),
    make_example("A pump displacement is 25 cm³/rev and speed is 1,200 rpm. Find ideal flow.", sp.Eq(Q,displacement*rpm), Q, [(displacement,25e-6,"m³/revolution"),(rpm,1200,"revolution / minute")], "meter ** 3 / minute"),
    make_example("A cylinder has 0.5 m stroke and extends at 0.1 m/s. Find extension time.", sp.Eq(time,stroke/v), time, [(stroke,0.5,"m"),(v,0.1,"m/s")], "second"),
    make_example("A pneumatic cylinder has piston area 0.01 m² and gauge pressure 600 kPa. Find ideal force.", sp.Eq(F,p*A), F, [(p,600000,"Pa"),(A,0.01,"m²")], "newton"),
    make_example("An actuator delivers 6 kW output from 8 kW hydraulic input. Find overall efficiency.", sp.Eq(eta,power/Pinput), eta, [(power,6000,"W"),(Pinput,8000,"W")], "percent"),
    make_example("A gas accumulator starts at 10 MPa and volume 2 L. Under isothermal compression to 20 MPa, find final gas volume.", sp.Eq(V2,p1*V1/p2), V2, [(p1,10e6,"Pa"),(V1,0.002,"m³"),(p2,20e6,"Pa")], "meter ** 3"),
    make_example("Oil flows at 3 m/s through a 20 m pipe of diameter 0.05 m. With f = 0.03, find Darcy head loss.", sp.Eq(head_loss,f*L/D*velocity**2/(2*9.81)), head_loss, [(f,0.03,"dimensionless"),(L,20,"m"),(D,0.05,"m"),(velocity,3,"m/s")], "meter"),
]
