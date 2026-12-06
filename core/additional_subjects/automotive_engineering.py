import sympy as sp

from ._helpers import make_example


s, v, mu, g, omega, r, F, rho, Cd, A, m, a, T, P, ratio, mdot, fuel, energy, Crr = sp.symbols(
    "s v mu g omega r F rho C_d A m a T P ratio m_dot fuel energy C_rr"
)

EXAMPLES = [
    make_example("A car travels at 20 m/s and brakes on a level road with μ = 0.7. Find ideal braking distance.", sp.Eq(s,v**2/(2*mu*g)), s, [(v,20,"m/s"),(mu,0.7,"dimensionless"),(g,9.81,"m/s²")], "meter"),
    make_example("A wheel of radius 0.3 m rotates at 80 rad/s. Find vehicle speed with no slip.", sp.Eq(v,omega*r), v, [(omega,80,"rad/s"),(r,0.3,"m")], "meter / second"),
    make_example("A car travels at 25 m/s through air (ρ = 1.2 kg/m³), with Cd = 0.3 and frontal area 2.2 m². Find aerodynamic drag.", sp.Eq(F,0.5*rho*Cd*A*v**2), F, [(rho,1.2,"kg/m³"),(Cd,0.3,"dimensionless"),(A,2.2,"m²"),(v,25,"m/s")], "newton"),
    make_example("A 1,500 kg car has rolling-resistance coefficient 0.012 on level ground. Find rolling resistance.", sp.Eq(F,Crr*m*g), F, [(Crr,0.012,"dimensionless"),(m,1500,"kg"),(g,9.81,"m/s²")], "newton"),
    make_example("A 1,200 kg vehicle accelerates at 2 m/s² on level ground, neglecting resistance. Find tractive force.", sp.Eq(F,m*a), F, [(m,1200,"kg"),(a,2,"m/s²")], "newton"),
    make_example("A wheel supplies 1,800 N tractive force at radius 0.32 m. Find wheel torque.", sp.Eq(T,F*r), T, [(F,1800,"N"),(r,0.32,"m")], "newton * meter"),
    make_example("An engine delivers 220 N·m at 3,000 rpm. Find mechanical power.", sp.Eq(P,T*2*sp.pi*omega/60), P, [(T,220,"N*m"),(omega,3000,"revolution / minute")], "watt"),
    make_example("An engine runs at 3,000 rpm through overall gear ratio 4:1. Find wheel speed.", sp.Eq(omega,3000/ratio), omega, [(ratio,4,"dimensionless")], "revolution / minute"),
    make_example("A vehicle consumes fuel at 0.001 kg/s while traveling at 20 m/s. Find fuel mass per kilometre.", sp.Eq(fuel,mdot*1000/v), fuel, [(mdot,0.001,"kg/s"),(v,20,"m/s")], "kilogram / kilometer"),
    make_example("A 1,600 kg vehicle at 15 m/s stops under ideal braking. Find kinetic energy converted mainly to heat.", sp.Eq(energy,m*v**2/2), energy, [(m,1600,"kg"),(v,15,"m/s")], "joule"),
]
