import sympy as sp

from ._helpers import make_example


y, K, tau, t, zeta, wn, ts, Mp, Kp, ess, R, C, fc, e, u, target = sp.symbols(
    "y K tau t zeta omega_n t_s M_p K_p e_ss R C f_c e u target"
)

EXAMPLES = [
    make_example("A proportional controller with loop gain K = 9 uses unity feedback. Find closed-loop step gain.", sp.Eq(y,K/(1+K)), y, [(K,9,"dimensionless")], "dimensionless"),
    make_example("A first-order system has time constant 2 s. Find its unit-step response at t = 3 s.", sp.Eq(y,1-sp.exp(-t/tau)), y, [(t,3,"s"),(tau,2,"s")], "dimensionless"),
    make_example("A second-order system has ζ = 0.5 and ωₙ = 4 rad/s. Estimate 2% settling time.", sp.Eq(ts,4/(zeta*wn)), ts, [(zeta,0.5,"dimensionless"),(wn,4,"rad/s")], "second"),
    make_example("A second-order system has damping ratio 0.4. Find fractional overshoot for a unit step.", sp.Eq(Mp,sp.exp(-zeta*sp.pi/sp.sqrt(1-zeta**2))), Mp, [(zeta,0.4,"dimensionless")], "percent"),
    make_example("A type-0 unity-feedback system has position error constant Kp = 19. Find unit-step steady-state error.", sp.Eq(ess,1/(1+Kp)), ess, [(Kp,19,"dimensionless")], "dimensionless"),
    make_example("An RC low-pass filter has R = 10 kΩ and C = 10 μF. Find cutoff frequency.", sp.Eq(fc,1/(2*sp.pi*R*C)), fc, [(R,10000,"ohm"),(C,10e-6,"F")], "hertz"),
    make_example("A unity-feedback loop has forward gain K = 4. Find sensitivity S = 1/(1+K).", sp.Eq(e,1/(1+K)), e, [(K,4,"dimensionless")], "dimensionless"),
    make_example("A first-order plant has τ = 5 s. Find time to reach 90% of a unit step.", sp.Eq(t,-tau*sp.log(1-y)), t, [(tau,5,"s"),(y,0.9,"dimensionless")], "second"),
    make_example("A second-order system has ζ = 0.5 and ωₙ = 8 rad/s. Find damped natural frequency.", sp.Eq(y,wn*sp.sqrt(1-zeta**2)), y, [(wn,8,"rad/s"),(zeta,0.5,"dimensionless")], "radian / second"),
    make_example("A sensor outputs 0.5 V at 20°C and 2.5 V at 100°C. Find linear sensitivity.", sp.Eq(K,(y-u)/(target-t)), K, [(y,2.5,"V"),(u,0.5,"V"),(target,100,"degree_Celsius"),(t,20,"degree_Celsius")], "volt / kelvin"),
]
