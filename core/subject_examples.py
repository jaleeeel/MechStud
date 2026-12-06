import sympy as sp


F, r, M, u, a, t, v, m, g, W, Fx, Fy, R, mu, N, Work, distance, omega = sp.symbols(
    "F r M u a t v m g W F_x F_y R mu N Work distance omega"
)
reaction_A, applied_P, beam_span, load_position, centripetal_F = sp.symbols(
    "R_A P beam_span load_position F_c"
)
sigma, stress_area, E, epsilon, delta_L, L, V, bending_M, c, I, nu, epsilon_t = sp.symbols(
    "sigma stress_area E epsilon delta_L L V bending_M c I nu epsilon_t"
)
torque, shaft_d, tau, P_cr, column_L, safety_factor, sigma_y, sigma_work = sp.symbols(
    "torque d_shaft tau P_cr column_L n sigma_y sigma_work"
)
Q, cp, delta_T, P, volume, gas_R, T, eta, Q_in, delta_U, Q_in_closed, W_out = sp.symbols(
    "Q c_p delta_T P volume R T eta Q_in delta_U Q_in_closed W_out"
)
T_hot, T_cold, h_fg, p, delta_V = sp.symbols("T_hot T_cold h_fg p delta_V")
T_initial, T_final, P_initial, P_final, Q_cold, W_input, COP = sp.symbols(
    "T_initial T_final P_initial P_final Q_cold W_input COP"
)
power_rate, mass_flow, delta_h = sp.symbols("power_rate mass_flow delta_h")
flow, area, velocity, rho, g_fluid, h, p1, p2, v1, v2 = sp.symbols(
    "flow area velocity rho g_fluid h p_1 p_2 v_1 v_2"
)
rho_fluid, V_displaced, area1, area2, velocity1, viscosity, reynolds, dynamic_pressure, D = sp.symbols(
    "rho_fluid V_displaced area_1 area_2 velocity_1 viscosity reynolds dynamic_pressure D"
)
friction_factor, pipe_length, head_loss, delta_pressure, pump_efficiency, pump_power, discharge_coeff = sp.symbols(
    "friction_factor pipe_length head_loss delta_pressure pump_efficiency pump_power discharge_coeff"
)

CORE_EXAMPLES = {
    "Engineering Mechanics": [
        {
            "problem": "A 250 N force acts perpendicular to a 0.4 m lever arm. Find the moment.",
            "equation": sp.Eq(M, F * r),
            "unknown": M,
            "givens": [(F, 250, "N"), (r, 0.4, "m")],
            "result_unit": "newton * meter",
        },
        {
            "problem": "A body starts at 3 m/s and accelerates at 2 m/s² for 5 s. Find its final speed.",
            "equation": sp.Eq(v, u + a * t),
            "unknown": v,
            "givens": [(u, 3, "m/s"), (a, 2, "m/s²"), (t, 5, "s")],
            "result_unit": "meter / second",
        },
        {
            "problem": "Find the weight of a 12 kg object using g = 9.81 m/s².",
            "equation": sp.Eq(W, m * g),
            "unknown": W,
            "givens": [(m, 12, "kg"), (g, 9.81, "m/s²")],
            "result_unit": "newton",
        },
        {
            "problem": "Two perpendicular forces of 300 N and 400 N act on a point. Find the resultant magnitude.",
            "equation": sp.Eq(R, sp.sqrt(Fx**2 + Fy**2)),
            "unknown": R,
            "givens": [(Fx, 300, "N"), (Fy, 400, "N")],
            "result_unit": "newton",
        },
        {
            "problem": "An 800 N block has coefficient of friction 0.25. Find limiting friction.",
            "equation": sp.Eq(F, mu * N),
            "unknown": F,
            "givens": [(mu, 0.25, "dimensionless"), (N, 800, "N")],
            "result_unit": "newton",
        },
        {
            "problem": "A 50 N force moves an object 3 m in its direction. Find work done.",
            "equation": sp.Eq(Work, F * distance),
            "unknown": Work,
            "givens": [(F, 50, "N"), (distance, 3, "m")],
            "result_unit": "joule",
        },
        {
            "problem": "A point on a wheel is 0.5 m from the axis and moves at 2 m/s. Find angular speed.",
            "equation": sp.Eq(v, omega * r),
            "unknown": omega,
            "givens": [(v, 2, "m/s"), (r, 0.5, "m")],
            "result_unit": "radian / second",
        },
        {
            "problem": "An 800 N point load acts 2 m from the left support of a 5 m simply supported beam. Find the left reaction.",
            "equation": sp.Eq(reaction_A, applied_P * (beam_span - load_position) / beam_span),
            "unknown": reaction_A,
            "givens": [(applied_P, 800, "N"), (beam_span, 5, "m"), (load_position, 2, "m")],
            "result_unit": "newton",
        },
        {
            "problem": "A 5 kg cart travels at 2 m/s. A constant 20 N net force acts for 3 s. Find its final speed.",
            "equation": sp.Eq(v, u + F * t / m),
            "unknown": v,
            "givens": [(u, 2, "m/s"), (F, 20, "N"), (t, 3, "s"), (m, 5, "kg")],
            "result_unit": "meter / second",
        },
        {
            "problem": "A 2 kg mass moves at 5 m/s in a circle of radius 1.25 m. Find the required centripetal force.",
            "equation": sp.Eq(centripetal_F, m * v**2 / r),
            "unknown": centripetal_F,
            "givens": [(m, 2, "kg"), (v, 5, "m/s"), (r, 1.25, "m")],
            "result_unit": "newton",
        },
    ],
    "Strength of Materials": [
        {
            "problem": "A 12 kN axial load acts on a bar with area 300 mm². Find normal stress.",
            "equation": sp.Eq(sigma, F / stress_area),
            "unknown": sigma,
            "givens": [(F, 12000, "N"), (stress_area, 300, "mm²")],
            "result_unit": "megapascal",
        },
        {
            "problem": "A 2 m rod elongates by 1.2 mm. Find its normal strain.",
            "equation": sp.Eq(epsilon, delta_L / L),
            "unknown": epsilon,
            "givens": [(delta_L, 0.0012, "m"), (L, 2, "m")],
            "result_unit": "dimensionless",
        },
        {
            "problem": "Stress is 150 MPa and Young's modulus is 200 GPa. Find elastic strain.",
            "equation": sp.Eq(sigma, E * epsilon),
            "unknown": epsilon,
            "givens": [(sigma, 150, "MPa"), (E, 200000, "MPa")],
            "result_unit": "dimensionless",
        },
        {
            "problem": "A 20 kN load stretches a 2 m bar with area 200 mm² and E = 200 GPa. Find elongation.",
            "equation": sp.Eq(delta_L, F * L / (stress_area * E)),
            "unknown": delta_L,
            "givens": [(F, 20000, "N"), (L, 2000, "mm"), (stress_area, 200, "mm²"), (E, 200000, "MPa")],
            "result_unit": "millimeter",
        },
        {
            "problem": "A 12 kN shear force acts over 600 mm². Find average shear stress.",
            "equation": sp.Eq(sigma, V / stress_area),
            "unknown": sigma,
            "givens": [(V, 12000, "N"), (stress_area, 600e-6, "m²")],
            "result_unit": "megapascal",
        },
        {
            "problem": "A beam has bending moment 1.5 kN·m, outer-fiber distance 50 mm and I = 8×10⁻⁶ m⁴. Find maximum bending stress.",
            "equation": sp.Eq(sigma, bending_M * c / I),
            "unknown": sigma,
            "givens": [(bending_M, 1500, "N*m"), (c, 0.05, "m"), (I, 8e-6, "m⁴")],
            "result_unit": "megapascal",
        },
        {
            "problem": "Axial strain is 0.001 and Poisson's ratio is 0.3. Find transverse strain.",
            "equation": sp.Eq(epsilon_t, -nu * epsilon),
            "unknown": epsilon_t,
            "givens": [(nu, 0.3, "dimensionless"), (epsilon, 0.001, "dimensionless")],
            "result_unit": "dimensionless",
        },
        {
            "problem": "A solid circular shaft of diameter 40 mm transmits 0.5 kN·m torque. Find its maximum torsional shear stress.",
            "equation": sp.Eq(tau, 16 * torque / (sp.pi * shaft_d**3)),
            "unknown": tau,
            "givens": [(torque, 500000, "N*mm"), (shaft_d, 40, "mm")],
            "result_unit": "megapascal",
        },
        {
            "problem": "A pinned column is 2 m long with E = 200 GPa and second moment of area 8×10⁻⁶ m⁴. Find its Euler critical load.",
            "equation": sp.Eq(P_cr, sp.pi**2 * E * I / column_L**2),
            "unknown": P_cr,
            "givens": [(E, 200e9, "Pa"), (I, 8e-6, "m⁴"), (column_L, 2, "m")],
            "result_unit": "newton",
        },
        {
            "problem": "A component has yield strength 250 MPa and working stress 125 MPa. Find its factor of safety.",
            "equation": sp.Eq(safety_factor, sigma_y / sigma_work),
            "unknown": safety_factor,
            "givens": [(sigma_y, 250, "MPa"), (sigma_work, 125, "MPa")],
            "result_unit": "dimensionless",
        },
    ],
    "Thermodynamics": [
        {
            "problem": "Heat 2 kg of water by 15 K with cₚ = 4.18 kJ/(kg·K). Find heat transfer.",
            "equation": sp.Eq(Q, m * cp * delta_T),
            "unknown": Q,
            "givens": [(m, 2, "kg"), (cp, 4.18, "kJ/(kg·K)"), (delta_T, 15, "K")],
            "result_unit": "kilojoule",
        },
        {
            "problem": "Find pressure of 1 mol ideal gas at 300 K in a 0.025 m³ container (R = 8.314 J/(mol·K)).",
            "equation": sp.Eq(P * volume, m * gas_R * T),
            "unknown": P,
            "givens": [(m, 1, "mol"), (gas_R, 8.314, "J/(mol·K)"), (T, 300, "K"), (volume, 0.025, "m³")],
            "result_unit": "pascal",
        },
        {
            "problem": "An engine produces 400 kJ work while receiving 1000 kJ heat. Find thermal efficiency.",
            "equation": sp.Eq(eta, W / Q_in),
            "unknown": eta,
            "givens": [(W, 400, "kJ"), (Q_in, 1000, "kJ")],
            "result_unit": "percent",
        },
        {
            "problem": "A closed system receives 600 kJ heat and does 250 kJ work. Find internal-energy change.",
            "equation": sp.Eq(delta_U, Q_in_closed - W_out),
            "unknown": delta_U,
            "givens": [(Q_in_closed, 600, "kJ"), (W_out, 250, "kJ")],
            "result_unit": "kilojoule",
        },
        {
            "problem": "A Carnot engine operates between 600 K and 300 K. Find maximum thermal efficiency.",
            "equation": sp.Eq(eta, 1 - T_cold / T_hot),
            "unknown": eta,
            "givens": [(T_cold, 300, "K"), (T_hot, 600, "K")],
            "result_unit": "percent",
        },
        {
            "problem": "Two kilograms of water evaporate with latent heat 2257 kJ/kg. Find heat required.",
            "equation": sp.Eq(Q, m * h_fg),
            "unknown": Q,
            "givens": [(m, 2, "kg"), (h_fg, 2257, "kJ/kg")],
            "result_unit": "kilojoule",
        },
        {
            "problem": "A gas expands 0.10 m³ at constant pressure 200 kPa. Find boundary work.",
            "equation": sp.Eq(W, p * delta_V),
            "unknown": W,
            "givens": [(p, 200000, "Pa"), (delta_V, 0.1, "m³")],
            "result_unit": "joule",
        },
        {
            "problem": "An ideal gas is heated at constant volume from 300 K and 100 kPa to 250 kPa. Find its final temperature.",
            "equation": sp.Eq(T_final, T_initial * P_final / P_initial),
            "unknown": T_final,
            "givens": [(T_initial, 300, "K"), (P_initial, 100000, "Pa"), (P_final, 250000, "Pa")],
            "result_unit": "kelvin",
        },
        {
            "problem": "A refrigerator removes 180 kJ of heat from its cold space while consuming 60 kJ of work. Find its coefficient of performance.",
            "equation": sp.Eq(COP, Q_cold / W_input),
            "unknown": COP,
            "givens": [(Q_cold, 180, "kJ"), (W_input, 60, "kJ")],
            "result_unit": "dimensionless",
        },
        {
            "problem": "A compressor handles 0.4 kg/s of gas with a specific enthalpy rise of 75 kJ/kg. Find the ideal power input.",
            "equation": sp.Eq(power_rate, mass_flow * delta_h),
            "unknown": power_rate,
            "givens": [(mass_flow, 0.4, "kg/s"), (delta_h, 75, "kJ/kg")],
            "result_unit": "kilowatt",
        },
    ],
    "Fluid Mechanics": [
        {
            "problem": "Water flows at 2.5 m/s through a pipe of area 0.02 m². Find volumetric flow rate.",
            "equation": sp.Eq(flow, area * velocity),
            "unknown": flow,
            "givens": [(area, 0.02, "m²"), (velocity, 2.5, "m/s")],
            "result_unit": "meter ** 3 / second",
        },
        {
            "problem": "Find gauge pressure 4 m below water (ρ = 1000 kg/m³, g = 9.81 m/s²).",
            "equation": sp.Eq(p, rho * g_fluid * h),
            "unknown": p,
            "givens": [(rho, 1000, "kg/m³"), (g_fluid, 9.81, "m/s²"), (h, 4, "m")],
            "result_unit": "pascal",
        },
        {
            "problem": "At equal elevation, water has p₁ = 120 kPa, v₁ = 2 m/s and v₂ = 5 m/s. Find p₂ (ρ = 1000 kg/m³).",
            "equation": sp.Eq(p1 + rho * v1**2 / 2, p2 + rho * v2**2 / 2),
            "unknown": p2,
            "givens": [(p1, 120000, "Pa"), (rho, 1000, "kg/m³"), (v1, 2, "m/s"), (v2, 5, "m/s")],
            "result_unit": "pascal",
        },
        {
            "problem": "Water flows at 2 m/s in a 0.04 m² section and enters a 0.02 m² section. Find downstream speed.",
            "equation": sp.Eq(area1 * velocity1, area2 * velocity),
            "unknown": velocity,
            "givens": [(area1, 0.04, "m²"), (velocity1, 2, "m/s"), (area2, 0.02, "m²")],
            "result_unit": "meter / second",
        },
        {
            "problem": "An object displaces 0.03 m³ water. Find buoyant force using ρ = 1000 kg/m³ and g = 9.81 m/s².",
            "equation": sp.Eq(F, rho_fluid * g_fluid * V_displaced),
            "unknown": F,
            "givens": [(rho_fluid, 1000, "kg/m³"), (g_fluid, 9.81, "m/s²"), (V_displaced, 0.03, "m³")],
            "result_unit": "newton",
        },
        {
            "problem": "Water (ρ = 1000 kg/m³, μ = 0.001 Pa·s) flows at 1 m/s through a 50 mm pipe. Find Reynolds number.",
            "equation": sp.Eq(reynolds, rho * velocity * D / viscosity),
            "unknown": reynolds,
            "givens": [(rho, 1000, "kg/m³"), (velocity, 1, "m/s"), (D, 0.05, "m"), (viscosity, 0.001, "Pa*s")],
            "result_unit": "dimensionless",
        },
        {
            "problem": "Water with density 1000 kg/m³ flows at 3 m/s. Find dynamic pressure.",
            "equation": sp.Eq(dynamic_pressure, rho * velocity**2 / 2),
            "unknown": dynamic_pressure,
            "givens": [(rho, 1000, "kg/m³"), (velocity, 3, "m/s")],
            "result_unit": "pascal",
        },
        {
            "problem": "Water flows at 2.5 m/s through a 50 m pipe of diameter 0.10 m. If the Darcy friction factor is 0.02, find the head loss.",
            "equation": sp.Eq(
                head_loss,
                friction_factor * (pipe_length / D) * velocity**2 / (2 * g_fluid),
            ),
            "unknown": head_loss,
            "givens": [
                (friction_factor, 0.02, "dimensionless"),
                (pipe_length, 50, "m"),
                (D, 0.10, "m"),
                (velocity, 2.5, "m/s"),
                (g_fluid, 9.81, "m/s²"),
            ],
            "result_unit": "meter",
        },
        {
            "problem": "A pump raises water pressure by 250 kPa at 0.020 m³/s. If its efficiency is 80%, find the input power.",
            "equation": sp.Eq(
                pump_power, delta_pressure * flow / pump_efficiency
            ),
            "unknown": pump_power,
            "givens": [
                (delta_pressure, 250, "kPa"),
                (flow, 0.020, "m³/s"),
                (pump_efficiency, 0.80, "dimensionless"),
            ],
            "result_unit": "kilowatt",
        },
        {
            "problem": "Water discharges through an orifice with discharge coefficient 0.62, area 500 mm², and head 2 m. Find the flow rate.",
            "equation": sp.Eq(
                flow, discharge_coeff * area * sp.sqrt(2 * g_fluid * h)
            ),
            "unknown": flow,
            "givens": [
                (discharge_coeff, 0.62, "dimensionless"),
                (area, 500e-6, "m²"),
                (h, 2, "m"),
                (g_fluid, 9.81, "m/s²"),
            ],
            "result_unit": "meter ** 3 / second",
        },
    ],
}
