FORMULAS = {
    "Engineering Mechanics": [
        {
            "name": "Force components",
            "latex": r"F_x = F\cos\theta,\qquad F_y = F\sin\theta",
            "description": "Resolve a planar force whose angle θ is measured from the positive x-axis.",
        },
        {
            "name": "Resultant of two perpendicular components",
            "latex": r"R = \sqrt{F_x^2 + F_y^2},\qquad \theta = \tan^{-1}\left(\frac{F_y}{F_x}\right)",
            "description": "Find the magnitude and direction of a planar resultant.",
        },
        {
            "name": "Static equilibrium in two dimensions",
            "latex": r"\sum F_x = 0,\qquad \sum F_y = 0,\qquad \sum M_O = 0",
            "description": "A rigid body in planar static equilibrium has zero net force and moment.",
        },
        {
            "name": "Moment of a force",
            "latex": r"\mathbf{M}_O = \mathbf{r}\times\mathbf{F},\qquad |M_O| = rF\sin\theta = Fd_\perp",
            "description": "The moment about O uses the position vector r from O to the force line of action.",
        },
        {
            "name": "Centroid of a composite area",
            "latex": r"\bar{x} = \frac{\sum_i A_i x_i}{\sum_i A_i},\qquad \bar{y} = \frac{\sum_i A_i y_i}{\sum_i A_i}",
            "description": "Use signed areas when holes or cut-outs are present.",
        },
        {
            "name": "Resultant of a distributed load",
            "latex": r"F_R = \int_a^b w(x)\,dx,\qquad \bar{x} = \frac{\int_a^b xw(x)\,dx}{F_R}",
            "description": "The resultant acts through the centroid of the load-intensity diagram.",
        },
        {
            "name": "Dry friction",
            "latex": r"F_s \leq \mu_s N,\qquad F_{s,\max}=\mu_s N,\qquad F_k=\mu_k N",
            "description": "Static friction is bounded; kinetic friction applies during sliding.",
        },
        {
            "name": "Constant-acceleration velocity",
            "latex": r"v = u + at",
            "description": "Linear motion with constant acceleration a over time t.",
        },
        {
            "name": "Constant-acceleration displacement",
            "latex": r"s = ut + \frac{1}{2}at^2",
            "description": "Displacement after time t from initial velocity u.",
        },
        {
            "name": "Velocity-displacement relation",
            "latex": r"v^2 = u^2 + 2as",
            "description": "Relates velocity and displacement without requiring elapsed time.",
        },
        {
            "name": "Newton's second law",
            "latex": r"\sum \mathbf{F} = m\mathbf{a}",
            "description": "The resultant external force equals mass times acceleration.",
        },
        {
            "name": "Work-energy principle",
            "latex": r"T_1 + \sum U_{1\to2} = T_2,\qquad T=\frac{1}{2}mv^2",
            "description": "Initial kinetic energy plus work by all forces equals final kinetic energy.",
        },
        {
            "name": "Linear impulse-momentum",
            "latex": r"\int_{t_1}^{t_2}\mathbf{F}\,dt = m\mathbf{v}_2 - m\mathbf{v}_1",
            "description": "The net impulse equals the change in linear momentum.",
        },
        {
            "name": "Rotational dynamics",
            "latex": r"\sum \tau = I\alpha,\qquad T_{\mathrm{rot}}=\frac{1}{2}I\omega^2",
            "description": "For rotation about a fixed axis, net torque equals mass moment of inertia times angular acceleration.",
        },
        {
            "name": "Circular motion",
            "latex": r"v = \omega r,\qquad a_n = \frac{v^2}{r}=\omega^2r",
            "description": "Tangential speed and normal (centripetal) acceleration for a path of radius r.",
        },
        {
            "name": "Mechanical power",
            "latex": r"P = \mathbf{F}\cdot\mathbf{v} = \tau\omega",
            "description": "Instantaneous translational or rotational power.",
        },
    ],
    "Strength of Materials": [
        {
            "name": "Average normal stress",
            "latex": r"\sigma = \frac{F}{A}",
            "description": "Axial force F divided by the cross-sectional area A.",
        },
        {
            "name": "Average shear stress",
            "latex": r"\tau_{\mathrm{avg}} = \frac{V}{A}",
            "description": "Average shear stress when the shear force is uniformly distributed over area A.",
        },
        {
            "name": "Normal strain",
            "latex": r"\epsilon = \frac{\Delta L}{L}",
            "description": "Change in length divided by original length.",
        },
        {
            "name": "Hooke's law",
            "latex": r"\sigma = E\epsilon,\qquad \tau = G\gamma",
            "description": "Linear-elastic normal and shear stress-strain relations.",
        },
        {
            "name": "Axial deformation of a prismatic bar",
            "latex": r"\delta = \frac{FL}{AE}",
            "description": "Axial elongation for a uniform, linearly elastic bar under constant axial force.",
        },
        {
            "name": "Poisson's ratio",
            "latex": r"\nu = -\frac{\epsilon_{\mathrm{transverse}}}{\epsilon_{\mathrm{axial}}}",
            "description": "Negative ratio of transverse strain to axial strain in a uniaxial test.",
        },
        {
            "name": "Shear strain relation",
            "latex": r"\gamma = \frac{\tau}{G}",
            "description": "Shear strain in the linear-elastic range.",
        },
        {
            "name": "Torsion of a circular shaft",
            "latex": r"\frac{T}{J} = \frac{\tau}{r} = \frac{G\phi}{L}",
            "description": "Elastic torsion relation for circular shafts; τ is evaluated at radius r.",
        },
        {
            "name": "Flexure formula",
            "latex": r"\frac{M}{I} = \frac{\sigma}{y} = \frac{E}{R}",
            "description": "Bending stress in a straight, linearly elastic beam under the usual beam assumptions.",
        },
        {
            "name": "Transverse shear stress in a beam",
            "latex": r"\tau = \frac{VQ}{It}",
            "description": "Beam shear formula, where Q is the first moment of area at the point of interest.",
        },
        {
            "name": "Elastic curve equation",
            "latex": r"EI\frac{d^2y}{dx^2}=M(x)",
            "description": "Small-deflection beam relation; sign depends on the adopted moment and deflection convention.",
        },
        {
            "name": "Simply supported beam with central point load",
            "latex": r"\delta_{\max} = \frac{FL^3}{48EI}",
            "description": "Maximum mid-span deflection for a simply supported beam with a centered point load.",
        },
        {
            "name": "Cantilever with end point load",
            "latex": r"\delta_{\mathrm{end}} = \frac{FL^3}{3EI}",
            "description": "End deflection for a cantilever beam with a point load at its free end.",
        },
        {
            "name": "Euler buckling load",
            "latex": r"P_{\mathrm{cr}} = \frac{\pi^2EI}{(KL)^2}",
            "description": "Elastic critical load for an ideal slender column; K is the effective-length factor.",
        },
        {
            "name": "Thermal stress when fully restrained",
            "latex": r"\sigma_{\mathrm{th}} = E\alpha\Delta T",
            "description": "Magnitude of thermal stress for a uniform temperature change with complete axial restraint.",
        },
        {
            "name": "Factor of safety",
            "latex": r"n = \frac{\text{failure strength}}{\text{allowable or applied stress}}",
            "description": "Use a failure criterion and allowable stress appropriate to the material and loading.",
        },
    ],
    "Thermodynamics": [
        {
            "name": "Ideal-gas equation",
            "latex": r"pV = mRT",
            "description": "For an ideal gas, with mass-specific gas constant R and absolute temperature T.",
        },
        {
            "name": "Closed-system first law",
            "latex": r"\Delta U + \Delta KE + \Delta PE = Q - W",
            "description": "Energy balance for a closed system; Q is heat added and W is work done by the system.",
        },
        {
            "name": "Steady-flow energy equation",
            "latex": r"\dot{Q}-\dot{W}=\sum_{\mathrm{out}}\dot{m}\left(h+\frac{V^2}{2}+gz\right)-\sum_{\mathrm{in}}\dot{m}\left(h+\frac{V^2}{2}+gz\right)",
            "description": "Steady control-volume energy balance, with kinetic and potential energy retained.",
        },
        {
            "name": "Enthalpy",
            "latex": r"h = u + pv",
            "description": "Specific enthalpy in terms of specific internal energy u and specific volume v.",
        },
        {
            "name": "Sensible heat at constant specific heat",
            "latex": r"Q = mc_p\Delta T",
            "description": "Heat transfer for a constant-pressure temperature change with approximately constant specific heat.",
        },
        {
            "name": "Specific heat ratio",
            "latex": r"\gamma = \frac{c_p}{c_v}",
            "description": "Ratio of constant-pressure to constant-volume specific heat.",
        },
        {
            "name": "Isentropic ideal-gas relations",
            "latex": r"pv^\gamma=\text{constant},\qquad Tv^{\gamma-1}=\text{constant}",
            "description": "Reversible adiabatic ideal-gas process with constant specific heats.",
        },
        {
            "name": "Thermal efficiency of a heat engine",
            "latex": r"\eta_{\mathrm{th}} = \frac{W_{\mathrm{net,out}}}{Q_{\mathrm{in}}}=1-\frac{Q_{\mathrm{out}}}{Q_{\mathrm{in}}}",
            "description": "Net work output divided by heat input over a complete cycle.",
        },
        {
            "name": "Carnot heat-engine efficiency",
            "latex": r"\eta_{\mathrm{Carnot}}=1-\frac{T_L}{T_H}",
            "description": "Maximum theoretical efficiency between two reservoirs; temperatures must be absolute.",
        },
        {
            "name": "Refrigerator coefficient of performance",
            "latex": r"\mathrm{COP}_R=\frac{Q_L}{W_{\mathrm{in}}}",
            "description": "Heat removed from the low-temperature space per unit work input.",
        },
        {
            "name": "Heat-pump coefficient of performance",
            "latex": r"\mathrm{COP}_{HP}=\frac{Q_H}{W_{\mathrm{in}}}=\mathrm{COP}_R+1",
            "description": "Heat delivered to the high-temperature space per unit work input for a cycle.",
        },
        {
            "name": "Entropy inequality",
            "latex": r"dS \geq \frac{\delta Q}{T}",
            "description": "Clausius inequality; equality holds for internally reversible heat transfer.",
        },
        {
            "name": "Air-standard Otto-cycle efficiency",
            "latex": r"\eta_{\mathrm{Otto}}=1-\frac{1}{r^{\gamma-1}}",
            "description": "Ideal air-standard Otto cycle with constant specific heats and compression ratio r.",
        },
    ],
    "Fluid Mechanics": [
        {
            "name": "Pressure",
            "latex": r"p = \frac{F}{A}",
            "description": "Normal force per unit area.",
        },
        {
            "name": "Hydrostatic pressure",
            "latex": r"p = p_0+\rho gh",
            "description": "Pressure at depth h in a static fluid of uniform density; p₀ is surface pressure.",
        },
        {
            "name": "Buoyant force",
            "latex": r"F_B = \rho_f g V_{\mathrm{displaced}}",
            "description": "Archimedes' principle: buoyancy equals the weight of displaced fluid.",
        },
        {
            "name": "Volumetric flow rate",
            "latex": r"Q = Av",
            "description": "For uniform average velocity v normal to cross-sectional area A.",
        },
        {
            "name": "Continuity equation",
            "latex": r"\dot{m}=\rho Av=\text{constant},\qquad A_1v_1=A_2v_2\ \text{(incompressible)}",
            "description": "Mass conservation for steady one-dimensional flow.",
        },
        {
            "name": "Bernoulli equation",
            "latex": r"\frac{p}{\rho g}+\frac{v^2}{2g}+z=\text{constant}",
            "description": "Along a streamline for steady, incompressible, inviscid flow with no shaft work or losses.",
        },
        {
            "name": "Reynolds number",
            "latex": r"\mathrm{Re}=\frac{\rho vD}{\mu}=\frac{vD}{\nu}",
            "description": "Dimensionless ratio of inertial to viscous effects; D is characteristic length.",
        },
        {
            "name": "Darcy-Weisbach head loss",
            "latex": r"h_f=f\frac{L}{D}\frac{v^2}{2g}",
            "description": "Major head loss in a straight pipe using the Darcy friction factor f.",
        },
        {
            "name": "Laminar pipe-flow pressure drop",
            "latex": r"\Delta p=\frac{128\mu LQ}{\pi D^4}",
            "description": "Hagen-Poiseuille relation for steady, fully developed laminar flow in a circular pipe.",
        },
        {
            "name": "Torricelli's law",
            "latex": r"v=\sqrt{2gh}",
            "description": "Ideal exit speed from a small opening at depth h below a large free surface.",
        },
        {
            "name": "Drag force",
            "latex": r"F_D=\frac{1}{2}C_D\rho Av^2",
            "description": "Drag estimate using drag coefficient C_D and reference area A.",
        },
    ],
    "Heat Transfer": [
        {
            "name": "Fourier's law of conduction",
            "latex": r"\dot{Q}_x=-kA\frac{dT}{dx}",
            "description": "One-dimensional conductive heat-transfer rate; the minus sign indicates heat flows down the temperature gradient.",
        },
        {
            "name": "Plane-wall conduction",
            "latex": r"\dot{Q}=\frac{kA(T_1-T_2)}{L}",
            "description": "Steady conduction through a plane wall with constant conductivity and no heat generation.",
        },
        {
            "name": "Conduction thermal resistance",
            "latex": r"R_{\mathrm{cond}}=\frac{L}{kA},\qquad \dot{Q}=\frac{\Delta T}{R_{\mathrm{cond}}}",
            "description": "Thermal-resistance form for one-dimensional plane-wall conduction.",
        },
        {
            "name": "Newton's law of cooling",
            "latex": r"\dot{Q}=hA(T_s-T_\infty)",
            "description": "Convection between a surface at Tₛ and surrounding fluid at T∞.",
        },
        {
            "name": "Convection thermal resistance",
            "latex": r"R_{\mathrm{conv}}=\frac{1}{hA}",
            "description": "Lumped thermal resistance for convection over area A.",
        },
        {
            "name": "Stefan-Boltzmann radiation",
            "latex": r"\dot{Q}_{\mathrm{rad}}=\epsilon\sigma_{\mathrm{SB}}A(T_s^4-T_{\mathrm{sur}}^4)",
            "description": "Net radiation exchange with a large surrounding surface; temperatures are absolute.",
        },
        {
            "name": "Log-mean temperature difference",
            "latex": r"\Delta T_{\mathrm{lm}}=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)}",
            "description": "Log-mean temperature difference for a heat exchanger when terminal temperature differences are positive.",
        },
        {
            "name": "Heat-exchanger rate",
            "latex": r"\dot{Q}=UA\Delta T_{\mathrm{lm}}",
            "description": "Overall heat-transfer relation using overall coefficient U and heat-transfer area A.",
        },
    ],
    "Machine Design": [
        {
            "name": "Power and torque",
            "latex": r"P=\tau\omega,\qquad \tau=\frac{60P}{2\pi n}",
            "description": "For rotational power P, torque τ, angular speed ω, and rotational speed n in revolutions per minute.",
        },
        {
            "name": "Shaft torsion",
            "latex": r"\tau_{\max}=\frac{Tc}{J},\qquad \phi=\frac{TL}{JG}",
            "description": "Maximum shear stress and angle of twist for a uniform circular shaft in elastic torsion.",
        },
        {
            "name": "Gear speed ratio",
            "latex": r"\frac{\omega_{\mathrm{out}}}{\omega_{\mathrm{in}}}=\frac{N_{\mathrm{in}}}{N_{\mathrm{out}}}",
            "description": "Ideal external gear pair; rotation directions are opposite.",
        },
        {
            "name": "Belt friction (capstan equation)",
            "latex": r"\frac{T_1}{T_2}=e^{\mu\theta}",
            "description": "Limiting tension ratio for a belt on a pulley with wrap angle θ in radians.",
        },
        {
            "name": "Linear spring force",
            "latex": r"F=kx,\qquad U_s=\frac{1}{2}kx^2",
            "description": "Hookean spring force and stored elastic energy.",
        },
        {
            "name": "Close-coiled helical spring stiffness",
            "latex": r"k=\frac{Gd^4}{8D^3n}",
            "description": "Approximate axial stiffness for a close-coiled spring with wire diameter d, mean coil diameter D, and active coils n.",
        },
        {
            "name": "Modified Goodman fatigue criterion",
            "latex": r"\frac{\sigma_a}{S_e}+\frac{\sigma_m}{S_{ut}}=\frac{1}{n}",
            "description": "Common linear fatigue design relation for normal stress with alternating stress σₐ and mean stress σₘ.",
        },
        {
            "name": "Basic bearing rating life",
            "latex": r"L_{10}=\left(\frac{C}{P}\right)^p\ \text{million revolutions}",
            "description": "Basic rating life: p = 3 for ball bearings and p = 10/3 for roller bearings.",
        },
    ],
    "Vibrations": [
        {
            "name": "Undamped natural frequency",
            "latex": r"\omega_n=\sqrt{\frac{k}{m}},\qquad f_n=\frac{\omega_n}{2\pi}",
            "description": "Natural angular frequency and frequency for a single-degree-of-freedom mass-spring system.",
        },
        {
            "name": "Critical damping coefficient",
            "latex": r"c_c=2\sqrt{km}",
            "description": "Viscous damping coefficient at the boundary between underdamped and overdamped response.",
        },
        {
            "name": "Damping ratio",
            "latex": r"\zeta=\frac{c}{c_c}=\frac{c}{2\sqrt{km}}",
            "description": "Actual viscous damping divided by critical damping.",
        },
        {
            "name": "Damped natural frequency",
            "latex": r"\omega_d=\omega_n\sqrt{1-\zeta^2}\qquad (0\leq\zeta<1)",
            "description": "Oscillation frequency of an underdamped single-degree-of-freedom system.",
        },
        {
            "name": "Small-angle simple pendulum",
            "latex": r"T=2\pi\sqrt{\frac{L}{g}}",
            "description": "Period for small angular oscillations of a point-mass pendulum of length L.",
        },
        {
            "name": "Frequency ratio",
            "latex": r"r=\frac{\omega}{\omega_n}",
            "description": "Forcing angular frequency divided by system natural angular frequency.",
        },
    ],
    "Manufacturing Processes": [
        {
            "name": "Spindle speed from cutting speed",
            "latex": r"N=\frac{1000V_c}{\pi D}",
            "description": "For cutting speed Vc in m/min and workpiece diameter D in mm, N is in rpm.",
        },
        {
            "name": "Turning material removal rate",
            "latex": r"\mathrm{MRR}=\pi D f d N",
            "description": "Approximate turning removal rate using diameter D, feed per revolution f, depth d, and spindle speed N.",
        },
        {
            "name": "Taylor tool-life equation",
            "latex": r"V T^n=C",
            "description": "Empirical relation between cutting speed V, tool life T, exponent n, and tool-work material constant C.",
        },
        {
            "name": "Casting solidification time",
            "latex": r"t_s=C_m\left(\frac{V}{A}\right)^n",
            "description": "Chvorinov's rule; mold constant and exponent depend on the casting and mold system.",
        },
    ],
    "Control Systems": [
        {
            "name": "First-order step response",
            "latex": r"y(t)=1-e^{-t/\tau}",
            "description": "Normalized unit-step response of a stable first-order system with time constant τ.",
        },
        {
            "name": "Second-order settling-time estimate",
            "latex": r"t_s\approx\frac{4}{\zeta\omega_n}",
            "description": "Approximate 2% settling time for a standard underdamped second-order response.",
        },
        {
            "name": "Percent overshoot",
            "latex": r"M_p=100e^{-\zeta\pi/\sqrt{1-\zeta^2}}",
            "description": "Percent overshoot of a standard underdamped second-order unit-step response.",
        },
        {
            "name": "Nyquist sampling criterion",
            "latex": r"f_s\geq 2f_{\max}",
            "description": "Minimum ideal sampling frequency to represent a band-limited signal without aliasing.",
        },
    ],
    "Materials Engineering": [
        {
            "name": "Engineering density",
            "latex": r"\rho=\frac{m}{V}",
            "description": "Mass per unit volume.",
        },
        {
            "name": "Linear thermal expansion",
            "latex": r"\Delta L=\alpha L_0\Delta T",
            "description": "Free expansion of a uniform isotropic bar for a moderate temperature change.",
        },
        {
            "name": "True strain",
            "latex": r"\epsilon_{\mathrm{true}}=\ln\left(\frac{L}{L_0}\right)",
            "description": "Logarithmic tensile strain based on instantaneous length.",
        },
        {
            "name": "Fick's first law",
            "latex": r"J=-D\frac{dC}{dx}",
            "description": "Diffusive flux is proportional to the negative concentration gradient.",
        },
    ],
    "Engineering Design": [
        {
            "name": "Factor of safety",
            "latex": r"n=\frac{\text{failure strength}}{\text{design stress}}",
            "description": "Compare the selected material failure strength to the design stress using a consistent criterion.",
        },
        {
            "name": "Thin-wall cylindrical pressure vessel",
            "latex": r"\sigma_h=\frac{pD}{2t},\qquad \sigma_l=\frac{pD}{4t}",
            "description": "Hoop and longitudinal stresses for a thin-walled closed cylinder; wall thickness is small relative to diameter.",
        },
        {
            "name": "Euler column buckling",
            "latex": r"P_{\mathrm{cr}}=\frac{\pi^2EI}{(KL)^2}",
            "description": "Elastic critical buckling load for an ideal slender column.",
        },
        {
            "name": "Thermal expansion",
            "latex": r"\Delta L=\alpha L\Delta T",
            "description": "Free length change of a member for uniform temperature change.",
        },
    ],
    "HVAC & Refrigeration": [
        {
            "name": "Sensible heating or cooling",
            "latex": r"\dot Q=\dot m c_p\Delta T",
            "description": "Sensible heat-transfer rate for a flowing fluid with approximately constant specific heat.",
        },
        {
            "name": "Refrigerator coefficient of performance",
            "latex": r"\mathrm{COP}_R=\frac{\dot Q_L}{\dot W_{\mathrm{in}}}",
            "description": "Cooling delivered per unit work input.",
        },
        {
            "name": "Humidity ratio",
            "latex": r"\omega=0.622\frac{p_v}{p-p_v}",
            "description": "Water-vapor mass per dry-air mass for an ideal-gas moist-air mixture.",
        },
        {
            "name": "Sensible heat ratio",
            "latex": r"\mathrm{SHR}=\frac{\dot Q_{\mathrm{sensible}}}{\dot Q_{\mathrm{total}}}",
            "description": "Fraction of total cooling load that is sensible.",
        },
    ],
    "Automotive Engineering": [
        {
            "name": "Aerodynamic drag",
            "latex": r"F_D=\frac{1}{2}\rho C_D A v^2",
            "description": "Drag force using air density, drag coefficient, frontal area, and vehicle speed.",
        },
        {
            "name": "Ideal braking distance",
            "latex": r"s=\frac{v^2}{2\mu g}",
            "description": "Level-road braking distance for constant tire-road friction; excludes driver reaction distance.",
        },
        {
            "name": "Rolling resistance",
            "latex": r"F_{rr}=C_{rr}mg",
            "description": "Approximate rolling resistance on a level road.",
        },
        {
            "name": "Engine power",
            "latex": r"P=T\omega",
            "description": "Rotational power from torque and angular velocity.",
        },
    ],
    "Power Plant & Energy Systems": [
        {
            "name": "Thermal efficiency",
            "latex": r"\eta_{\mathrm{th}}=\frac{\dot W_{\mathrm{net}}}{\dot Q_{\mathrm{in}}}",
            "description": "Net power output divided by thermal input rate.",
        },
        {
            "name": "Turbine power",
            "latex": r"\dot W_t=\dot m(h_{\mathrm{in}}-h_{\mathrm{out}})",
            "description": "Ideal steady-flow turbine power from mass flow and enthalpy drop.",
        },
        {
            "name": "Pump hydraulic power",
            "latex": r"\dot W_{\mathrm{in}}=\frac{\Delta p\,\dot V}{\eta_p}",
            "description": "Pump input power for pressure rise Δp, volume flow rate, and pump efficiency.",
        },
        {
            "name": "Capacity factor",
            "latex": r"\mathrm{CF}=\frac{E_{\mathrm{actual}}}{P_{\mathrm{rated}}\,t}",
            "description": "Actual energy produced divided by maximum possible energy over the period.",
        },
    ],
    "Mechatronics": [
        {
            "name": "Voltage divider",
            "latex": r"V_{\mathrm{out}}=V_{\mathrm{in}}\frac{R_2}{R_1+R_2}",
            "description": "Output across R₂ for an unloaded two-resistor divider.",
        },
        {
            "name": "PWM average voltage",
            "latex": r"V_{\mathrm{avg}}=D V_{\mathrm{in}}",
            "description": "Ideal average switched voltage for duty cycle D between 0 and 1.",
        },
        {
            "name": "ADC quantization step",
            "latex": r"\Delta V\approx\frac{V_{\mathrm{ref}}}{2^n}",
            "description": "Approximate voltage per count for an n-bit converter spanning the reference range.",
        },
        {
            "name": "Encoder angular resolution",
            "latex": r"\Delta\theta=\frac{2\pi}{N}",
            "description": "Angular increment per count for an encoder with N counts per revolution.",
        },
    ],
    "Hydraulics & Pneumatics": [
        {
            "name": "Actuator force",
            "latex": r"F=pA",
            "description": "Ideal force from gauge pressure acting over piston area.",
        },
        {
            "name": "Cylinder speed",
            "latex": r"v=\frac{\dot V}{A}",
            "description": "Piston speed from volumetric flow and effective piston area.",
        },
        {
            "name": "Hydraulic power",
            "latex": r"\dot W_h=\Delta p\,\dot V",
            "description": "Fluid power transmitted by pressure difference and volume flow rate.",
        },
        {
            "name": "Isothermal gas accumulator",
            "latex": r"p_1V_1=p_2V_2",
            "description": "Ideal-gas pressure-volume relation for an isothermal accumulator process.",
        },
    ],
}
