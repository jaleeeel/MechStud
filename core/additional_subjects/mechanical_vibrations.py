import sympy as sp

from ._helpers import make_example


wn, k, m, c, zeta, wd, t, x0, x, F0, r, I, kt, me, e, omega = sp.symbols(
    "omega_n k m c zeta omega_d t x_0 x F_0 r I k_t m_e e omega"
)

EXAMPLES = [
    make_example("A 5 kg mass is attached to a 2,000 N/m spring. Find undamped natural frequency.", sp.Eq(wn,sp.sqrt(k/m)), wn, [(k,2000,"N/m"),(m,5,"kg")], "radian / second"),
    make_example("A 3 kg mass on a 1,200 N/m spring oscillates freely. Find natural period.", sp.Eq(t,2*sp.pi*sp.sqrt(m/k)), t, [(m,3,"kg"),(k,1200,"N/m")], "second"),
    make_example("Find critical damping for a 4 kg mass and a 900 N/m spring.", sp.Eq(c,2*sp.sqrt(k*m)), c, [(k,900,"N/m"),(m,4,"kg")], "newton * second / meter"),
    make_example("A system has m = 2 kg, k = 800 N/m and damping c = 16 N·s/m. Find damping ratio.", sp.Eq(zeta,c/(2*sp.sqrt(k*m))), zeta, [(c,16,"N*s/m"),(k,800,"N/m"),(m,2,"kg")], "dimensionless"),
    make_example("A system has ωₙ = 20 rad/s and ζ = 0.25. Find damped natural frequency.", sp.Eq(wd,wn*sp.sqrt(1-zeta**2)), wd, [(wn,20,"rad/s"),(zeta,0.25,"dimensionless")], "radian / second"),
    make_example("An underdamped system has x₀ = 20 mm, ζ = 0.1, ωₙ = 10 rad/s, ωd = 9.95 rad/s. Find x at 0.5 s.", sp.Eq(x,x0*sp.exp(-zeta*wn*t)*sp.cos(wd*t)), x, [(x0,0.02,"m"),(zeta,0.1,"dimensionless"),(wn,10,"rad/s"),(wd,9.95,"rad/s"),(t,0.5,"s")], "meter"),
    make_example("A 100 N harmonic force acts on k = 10 kN/m at frequency ratio 0.8 and ζ = 0.1. Find displacement amplitude.", sp.Eq(x,F0/k/sp.sqrt((1-r**2)**2+(2*zeta*r)**2)), x, [(F0,100,"N"),(k,10000,"N/m"),(r,0.8,"dimensionless"),(zeta,0.1,"dimensionless")], "meter"),
    make_example("A base-excited system has frequency ratio 2 and damping ratio 0.1. Find displacement transmissibility.", sp.Eq(x,sp.sqrt((1+(2*zeta*r)**2)/((1-r**2)**2+(2*zeta*r)**2))), x, [(r,2,"dimensionless"),(zeta,0.1,"dimensionless")], "dimensionless"),
    make_example("A rotor has unbalance mass 0.02 kg at eccentricity 5 mm and spins at 100 rad/s. Find excitation force.", sp.Eq(F0,me*e*omega**2), F0, [(me,0.02,"kg"),(e,0.005,"m"),(omega,100,"rad/s")], "newton"),
    make_example("A torsional oscillator has inertia 0.5 kg·m² and stiffness 200 N·m/rad. Find natural frequency.", sp.Eq(wn,sp.sqrt(kt/I)), wn, [(kt,200,"N*m/rad"),(I,0.5,"kg*m²")], "radian / second"),
]
