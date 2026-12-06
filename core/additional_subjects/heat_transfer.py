import sympy as sp

from ._helpers import make_example


q, k, A, T1, T2, L, h, Ts, Tinf, eps, sigma, D1, D2 = sp.symbols(
    "q k A T_1 T_2 L h T_s T_inf epsilon sigma D_1 D_2"
)
U, lmtd, m, cp, rho, V, Ti, t = sp.symbols("U DeltaT_lm m c_p rho V T_i t")

EXAMPLES = [
    make_example("A 0.12 m wall (k = 1.4 W/(m·K), area 8 m²) separates surfaces at 100°C and 25°C. Find heat-transfer rate.", sp.Eq(q, k*A*(T1-T2)/L), q, [(k,1.4,"W/(m*K)"),(A,8,"m²"),(T1,100,"°C"),(T2,25,"°C"),(L,0.12,"m")], "watt"),
    make_example("Air flows over a 2 m² plate at 80°C; ambient air is 20°C and h = 25 W/(m²·K). Find convection heat loss.", sp.Eq(q,h*A*(Ts-Tinf)), q, [(h,25,"W/(m²*K)"),(A,2,"m²"),(Ts,80,"°C"),(Tinf,20,"°C")], "watt"),
    make_example("A surface (ε = 0.8, A = 1.5 m²) at 500 K radiates to surroundings at 300 K. Find net radiation rate.", sp.Eq(q,eps*sigma*A*(Ts**4-Tinf**4)), q, [(eps,0.8,"dimensionless"),(sigma,5.670374419e-8,"W/(m²*K⁴)"),(A,1.5,"m²"),(Ts,500,"K"),(Tinf,300,"K")], "watt"),
    make_example("A 0.2 m slab (k = 0.8 W/(m·K), area 10 m²) has a 50 K temperature drop. Find its conduction resistance.", sp.Eq(q,L/(k*A)), q, [(L,0.2,"m"),(k,0.8,"W/(m*K)"),(A,10,"m²")], "kelvin / watt"),
    make_example("A surface with h = 15 W/(m²·K) and area 4 m² exchanges heat by convection. Find its convection resistance.", sp.Eq(q,1/(h*A)), q, [(h,15,"W/(m²*K)"),(A,4,"m²")], "kelvin / watt"),
    make_example("A heat exchanger has U = 600 W/(m²·K), area 12 m², and LMTD 18 K. Find heat-transfer rate.", sp.Eq(q,U*A*lmtd), q, [(U,600,"W/(m²*K)"),(A,12,"m²"),(lmtd,18,"K")], "watt"),
    make_example("A cylindrical pipe (k = 16 W/(m·K), L = 2 m) conducts heat between radii 0.02 and 0.03 m. Find radial resistance.", sp.Eq(q,sp.log(D2/D1)/(2*sp.pi*k*L)), q, [(D1,0.02,"m"),(D2,0.03,"m"),(k,16,"W/(m*K)"),(L,2,"m")], "kelvin / watt"),
    make_example("A 1 kg component (cₚ = 900 J/(kg·K)) cools by 40 K. Find heat removed.", sp.Eq(q,m*cp*(T1-T2)), q, [(m,1,"kg"),(cp,900,"J/(kg*K)"),(T1,100,"K"),(T2,60,"K")], "joule"),
    make_example("A lumped body (h = 20 W/(m²·K), A = 0.5 m², ρ = 7800 kg/m³, V = 0.002 m³, cₚ = 500 J/(kg·K)) cools for 100 s in 20°C air from 100°C. Find its temperature.", sp.Eq(Ts,Tinf+(Ti-Tinf)*sp.exp(-h*A*t/(rho*V*cp))), Ts, [(Tinf,20,"°C"),(Ti,100,"°C"),(h,20,"W/(m²*K)"),(A,0.5,"m²"),(t,100,"s"),(rho,7800,"kg/m³"),(V,0.002,"m³"),(cp,500,"J/(kg*K)")], "degree_Celsius"),
    make_example("A heat exchanger has U = 350 W/(m²·K), area 5 m², and terminal differences 40 K and 20 K. Find heat rate using LMTD.", sp.Eq(q,U*A*(T1-T2)/sp.log(T1/T2)), q, [(U,350,"W/(m²*K)"),(A,5,"m²"),(T1,40,"K"),(T2,20,"K")], "watt"),
]
