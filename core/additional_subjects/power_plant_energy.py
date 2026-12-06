import sympy as sp

from ._helpers import make_example


q, mdot, h1, h2, Wt, Wp, P, eta, Qin, capacity, energy, time, dp, v, pump_eta, Tlow, Thigh = sp.symbols(
    "q m_dot h_1 h_2 W_t W_p P eta Q_in capacity energy time DeltaP v eta_p T_low T_high"
)

EXAMPLES = [
    make_example("Steam flows at 2 kg/s through a boiler; enthalpy rises from 500 to 3,000 kJ/kg. Find heat input rate.", sp.Eq(q,mdot*(h2-h1)), q, [(mdot,2,"kg/s"),(h1,500000,"J/kg"),(h2,3000000,"J/kg")], "watt"),
    make_example("A turbine receives 5 kg/s steam and drops enthalpy by 700 kJ/kg. Find ideal turbine power.", sp.Eq(P,mdot*(h1-h2)), P, [(mdot,5,"kg/s"),(h1,3200000,"J/kg"),(h2,2500000,"J/kg")], "watt"),
    make_example("A Rankine cycle turbine produces 40 MW and feed pump consumes 0.5 MW. Find net cycle power.", sp.Eq(P,Wt-Wp), P, [(Wt,40e6,"W"),(Wp,0.5e6,"W")], "watt"),
    make_example("A plant produces 30 MW net from 75 MW heat input. Find thermal efficiency.", sp.Eq(eta,P/Qin), eta, [(P,30e6,"W"),(Qin,75e6,"W")], "percent"),
    make_example("A pump delivers 0.02 m³/s against a pressure rise of 500 kPa at 80% efficiency. Find input power.", sp.Eq(P,dp*v/pump_eta), P, [(dp,500000,"Pa"),(v,0.02,"m³/s"),(pump_eta,0.8,"dimensionless")], "watt"),
    make_example("A 100 MW plant operates at 80% capacity factor for 24 hours. Find generated energy.", sp.Eq(energy,capacity*time*eta), energy, [(capacity,100e6,"W"),(time,24*3600,"s"),(eta,0.8,"dimensionless")], "joule"),
    make_example("A plant uses 900 MW thermal input to generate 300 MW electricity. Find heat-input/output ratio.", sp.Eq(eta,Qin/P), eta, [(Qin,900e6,"W"),(P,300e6,"W")], "dimensionless"),
    make_example("Steam flow is 20 kg/s and turbine enthalpy drop is 800 kJ/kg. Find turbine power.", sp.Eq(P,mdot*(h1-h2)), P, [(mdot,20,"kg/s"),(h1,3400000,"J/kg"),(h2,2600000,"J/kg")], "watt"),
    make_example("A plant receives 6.5 MW heat and produces 4 MW useful output. Find heat-rejection rate.", sp.Eq(q,Qin-P), q, [(Qin,6.5e6,"W"),(P,4e6,"W")], "watt"),
    make_example("A Carnot engine operates between 800 K and 300 K. Find maximum thermal efficiency.", sp.Eq(eta,1-Tlow/Thigh), eta, [(Tlow,300,"K"),(Thigh,800,"K")], "percent"),
]
