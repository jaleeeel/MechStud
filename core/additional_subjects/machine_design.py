import sympy as sp

from ._helpers import make_example


tau, T, J, phi, L, G, P, n, N1, N2, k, d, D, coils, C, load, life, p, F, A, E, I, x = sp.symbols(
    "tau T J phi L G P n N_1 N_2 k d D coils C load life p F A E I x"
)
mu, theta = sp.symbols("mu theta")

EXAMPLES = [
    make_example("A solid 40 mm diameter shaft transmits 250 N·m. Find maximum torsional shear stress.", sp.Eq(tau,16*T/(sp.pi*d**3)), tau, [(T,250,"N*m"),(d,0.04,"m")], "pascal"),
    make_example("A solid shaft 1.2 m long (diameter 40 mm, G = 80 GPa) transmits 200 N·m. Find its twist angle.", sp.Eq(phi,32*T*L/(sp.pi*G*d**4)), phi, [(T,200,"N*m"),(L,1.2,"m"),(G,80e9,"Pa"),(d,0.04,"m")], "radian"),
    make_example("A belt has μ = 0.3 and wraps 180° around a pulley. Slack-side tension is 200 N. Find limiting tight-side tension.", sp.Eq(T,200*sp.exp(mu*theta)), T, [(mu,0.3,"dimensionless"),(theta,sp.pi,"radian")], "newton"),
    make_example("A 20-tooth driver turns at 1200 rpm and drives a 60-tooth gear. Find output speed.", sp.Eq(n,N1*1200/N2), n, [(N1,20,"dimensionless"),(N2,60,"dimensionless")], "revolution / minute"),
    make_example("A spring uses wire d = 8 mm, mean coil diameter 64 mm, 10 active coils, and G = 79 GPa. Find stiffness.", sp.Eq(k,G*d**4/(8*D**3*coils)), k, [(G,79e9,"Pa"),(d,0.008,"m"),(D,0.064,"m"),(coils,10,"dimensionless")], "newton / meter"),
    make_example("A bearing has dynamic rating C = 30 kN, load 5 kN, and ball-bearing exponent 3. Find L10 life in million revolutions.", sp.Eq(life,(C/load)**3), life, [(C,30,"kN"),(load,5,"kN")], "dimensionless"),
    make_example("A 4 kW motor turns at 1200 rpm. Find ideal shaft torque.", sp.Eq(T,P*60/(2*sp.pi*n)), T, [(P,4000,"W"),(n,1200,"revolution / minute")], "newton * meter"),
    make_example("A linear spring with stiffness 18 kN/m is compressed 25 mm. Find spring force.", sp.Eq(F,k*x), F, [(k,18000,"N/m"),(x,0.025,"m")], "newton"),
    make_example("A steel bolt carries 24 kN in tension over an area of 120 mm². Find average tensile stress.", sp.Eq(tau,F/A), tau, [(F,24000,"N"),(A,120e-6,"m²")], "pascal"),
    make_example("A simply supported beam carries a central 2 kN load over 2 m. For E = 200 GPa and I = 8×10⁻⁶ m⁴, find maximum deflection.", sp.Eq(x,F*L**3/(48*E*I)), x, [(F,2000,"N"),(L,2,"m"),(E,200e9,"Pa"),(I,8e-6,"m⁴")], "meter"),
]
