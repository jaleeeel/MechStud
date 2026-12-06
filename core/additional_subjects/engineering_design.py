import sympy as sp

from ._helpers import make_example


n, Sy, sigma, t, p, D, S, F, A, delta, P, T, omega, k, keq, k1, k2, L, E, I, K, N1, N2, N, alpha, DT = sp.symbols(
    "n S_y sigma t p D S F A delta P T omega k k_eq k_1 k_2 L E I K N_1 N_2 N alpha DeltaT"
)

EXAMPLES = [
    make_example("A part has yield strength 250 MPa and working stress 100 MPa. Find yield-based factor of safety.", sp.Eq(n,Sy/sigma), n, [(Sy,250e6,"Pa"),(sigma,100e6,"Pa")], "dimensionless"),
    make_example("A thin cylinder has pressure 2 MPa, diameter 0.5 m, and allowable stress 100 MPa. Find minimum hoop-stress wall thickness.", sp.Eq(t,p*D/(2*S)), t, [(p,2e6,"Pa"),(D,0.5,"m"),(S,100e6,"Pa")], "meter"),
    make_example("A 30 kN load is shared by four identical bolts, each with area 50 mm². Find average stress per bolt.", sp.Eq(sigma,F/(4*A)), sigma, [(F,30000,"N"),(A,50e-6,"m²")], "pascal"),
    make_example("A simply supported beam carries a 1.5 kN central load over 1.8 m. For E = 200 GPa, I = 6×10⁻⁶ m⁴, find midspan deflection.", sp.Eq(delta,F*L**3/(48*E*I)), delta, [(F,1500,"N"),(L,1.8,"m"),(E,200e9,"Pa"),(I,6e-6,"m⁴")], "meter"),
    make_example("A pinned column has E = 200 GPa, I = 2×10⁻⁶ m⁴ and length 2 m. Find Euler critical load.", sp.Eq(F,sp.pi**2*E*I/(K*L)**2), F, [(E,200e9,"Pa"),(I,2e-6,"m⁴"),(K,1,"dimensionless"),(L,2,"m")], "newton"),
    make_example("A drive transmits 5 kW at 1,500 rpm. Find shaft torque.", sp.Eq(T,P/(2*sp.pi*N/60)), T, [(P,5000,"W"),(N,1500,"revolution / minute")], "newton * meter"),
    make_example("Two springs of 1,000 N/m and 1,500 N/m are connected in parallel. Find equivalent stiffness.", sp.Eq(keq,k1+k2), keq, [(k1,1000,"N/m"),(k2,1500,"N/m")], "newton / meter"),
    make_example("Two springs of 1,000 N/m and 1,500 N/m are connected in series. Find equivalent stiffness.", sp.Eq(keq,k1*k2/(k1+k2)), keq, [(k1,1000,"N/m"),(k2,1500,"N/m")], "newton / meter"),
    make_example("A 20-tooth gear drives a 60-tooth gear at 900 rpm. Find driven gear speed.", sp.Eq(omega,N1*900/N2), omega, [(N1,20,"dimensionless"),(N2,60,"dimensionless")], "revolution / minute"),
    make_example("A 2 m aluminum rod (α = 23×10⁻⁶ K⁻¹) experiences a 50 K rise. Find free thermal expansion.", sp.Eq(delta,alpha*L*DT), delta, [(alpha,23e-6,"1/K"),(L,2,"m"),(DT,50,"K")], "meter"),
]
