import sympy as sp

from ._helpers import make_example


rho, m, V, alpha, L, L0, delta_T, eps, sigma, F, A, E, f, E1, E2, J, D, D0, C1, C2, R, temp, Q, strain, delta_L = sp.symbols(
    "rho m V alpha L L_0 DeltaT epsilon sigma F A E f E_1 E_2 J D D_0 C_1 C_2 R T Q strain delta_L"
)

EXAMPLES = [
    make_example("A metal sample has mass 2.7 kg and volume 0.001 m³. Find density.", sp.Eq(rho,m/V), rho, [(m,2.7,"kg"),(V,0.001,"m³")], "kilogram / meter ** 3"),
    make_example("A 2 m steel bar (α = 12×10⁻⁶ K⁻¹) is heated by 80 K. Find thermal expansion.", sp.Eq(delta_L,alpha*L*delta_T), delta_L, [(alpha,12e-6,"1/K"),(L,2,"m"),(delta_T,80,"K")], "meter"),
    make_example("A specimen stretches from 50 mm to 55 mm. Find true strain.", sp.Eq(strain,sp.log(L/L0)), strain, [(L,55,"mm"),(L0,50,"mm")], "dimensionless"),
    make_example("A tensile specimen carries 30 kN over 150 mm². Find engineering stress.", sp.Eq(sigma,F/A), sigma, [(F,30000,"N"),(A,150e-6,"m²")], "pascal"),
    make_example("A material has stress 120 MPa and elastic strain 0.0006. Find Young's modulus.", sp.Eq(E,sigma/eps), E, [(sigma,120e6,"Pa"),(eps,0.0006,"dimensionless")], "pascal"),
    make_example("A composite has 60% fiber (E₁ = 70 GPa) and 40% matrix (E₂ = 3 GPa). Find longitudinal modulus.", sp.Eq(E,f*E1+(1-f)*E2), E, [(f,0.6,"dimensionless"),(E1,70e9,"Pa"),(E2,3e9,"Pa")], "pascal"),
    make_example("Carbon diffuses through 2 mm with D = 1×10⁻¹¹ m²/s and concentration difference 4 kg/m³. Find flux magnitude.", sp.Eq(J,D*(C1-C2)/L), J, [(D,1e-11,"m²/s"),(C1,4,"kg/m³"),(C2,0,"kg/m³"),(L,0.002,"m")], "kilogram / meter ** 2 / second"),
    make_example("Diffusion has D₀ = 2×10⁻⁵ m²/s, Q = 80 kJ/mol, R = 8.314 J/(mol·K), T = 1000 K. Find diffusivity.", sp.Eq(D,D0*sp.exp(-Q/(R*temp))), D, [(D0,2e-5,"m²/s"),(Q,80000,"J/mol"),(R,8.314,"J/(mol*K)"),(temp,1000,"K")], "meter ** 2 / second"),
    make_example("A material has yield strength 300 MPa and Young's modulus 200 GPa. Estimate elastic resilience per unit volume.", sp.Eq(J,sigma**2/(2*E)), J, [(sigma,300e6,"Pa"),(E,200e9,"Pa")], "joule / meter ** 3"),
    make_example("A 50 mm gauge length extends by 2 mm. Find engineering strain.", sp.Eq(eps,delta_L/L), eps, [(delta_L,0.002,"m"),(L,0.05,"m")], "dimensionless"),
]
