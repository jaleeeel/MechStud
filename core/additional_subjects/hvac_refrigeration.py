import sympy as sp

from ._helpers import make_example


q, m, cp, T1, T2, hfg, QL, W, QH, mdot, h1, h2, pv, p, w, rho, Vdot, sensible, total, eta, f, L, D, velocity = sp.symbols(
    "q m c_p T_1 T_2 h_fg Q_L W Q_H m_dot h_1 h_2 p_v p w rho V_dot sensible total eta f L D velocity"
)

EXAMPLES = [
    make_example("An air stream of 0.8 kg/s is cooled with cₚ = 1.005 kJ/(kg·K) from 30°C to 15°C. Find sensible cooling rate.", sp.Eq(q,m*cp*(T1-T2)), q, [(m,0.8,"kg/s"),(cp,1005,"J/(kg*K)"),(T1,30,"degree_Celsius"),(T2,15,"degree_Celsius")], "watt"),
    make_example("A coil condenses 0.02 kg/s water; latent heat is 2,450 kJ/kg. Find latent cooling rate.", sp.Eq(q,m*hfg), q, [(m,0.02,"kg/s"),(hfg,2450e3,"J/kg")], "watt"),
    make_example("A refrigerator removes 6 kW heat using 2 kW input. Find COP.", sp.Eq(eta,QL/W), eta, [(QL,6000,"W"),(W,2000,"W")], "dimensionless"),
    make_example("A heat pump delivers 12 kW while consuming 3 kW. Find heating COP.", sp.Eq(eta,QH/W), eta, [(QH,12000,"W"),(W,3000,"W")], "dimensionless"),
    make_example("Refrigerant flows at 0.05 kg/s through a compressor; enthalpy rises from 400 to 450 kJ/kg. Find compressor power.", sp.Eq(q,mdot*(h2-h1)), q, [(mdot,0.05,"kg/s"),(h1,400000,"J/kg"),(h2,450000,"J/kg")], "watt"),
    make_example("Air is at 101.3 kPa total pressure with water-vapor pressure 2 kPa. Find humidity ratio using ε = 0.622.", sp.Eq(w,0.622*pv/(p-pv)), w, [(pv,2000,"Pa"),(p,101300,"Pa")], "dimensionless"),
    make_example("An air handler moves 1.2 kg/s of air with density 1.2 kg/m³. Find volumetric flow.", sp.Eq(Vdot,mdot/rho), Vdot, [(mdot,1.2,"kg/s"),(rho,1.2,"kg/m³")], "meter ** 3 / second"),
    make_example("A zone requires 5 kW sensible cooling and 2 kW latent cooling. Find sensible heat ratio.", sp.Eq(eta,sensible/total), eta, [(sensible,5000,"W"),(total,7000,"W")], "dimensionless"),
    make_example("Air flows at 4 m/s through a 0.25 m duct 20 m long. With f = 0.02, find Darcy-Weisbach head loss.", sp.Eq(q,f*L/D*velocity**2/(2*9.81)), q, [(f,0.02,"dimensionless"),(L,20,"m"),(D,0.25,"m"),(velocity,4,"m/s")], "meter"),
    make_example("A cooling load is 10.55 kW. Using 3.517 kW per refrigeration ton, find capacity in tons.", sp.Eq(eta,q/3517), eta, [(q,10550,"W")], "dimensionless"),
]
