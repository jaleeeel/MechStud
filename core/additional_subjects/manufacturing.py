import sympy as sp

from ._helpers import make_example


N, Vc, D, MRR, f, depth, width, ft, teeth, time, length, C, life, exponent, force, shear, perimeter, thickness, solid_time, modulus, volume, area = sp.symbols(
    "N V_c D MRR f depth width f_t teeth time length C life exponent force tau perimeter thickness solid_time modulus volume area"
)
current, voltage, eta, speed, bead_width, bead_height, heat_input = sp.symbols(
    "current voltage eta speed bead_width bead_height heat_input"
)

EXAMPLES = [
    make_example("A lathe cuts a 50 mm bar at 120 m/min. Find spindle speed.", sp.Eq(N,1000*Vc/(sp.pi*D)), N, [(Vc,120,"meter / minute"),(D,50,"mm")], "revolution / minute"),
    make_example("Turning at 600 rpm uses feed 0.25 mm/rev and depth 2 mm on a 40 mm bar. Find material removal rate.", sp.Eq(MRR,sp.pi*D*f*depth*N), MRR, [(D,40,"mm"),(f,0.25,"mm/revolution"),(depth,2,"mm"),(N,600,"revolution / minute")], "millimeter ** 3 / minute"),
    make_example("Drill a 12 mm hole at 500 rpm and feed 0.15 mm/rev. Find material removal rate.", sp.Eq(MRR,sp.pi*D**2*f*N/4), MRR, [(D,12,"mm"),(f,0.15,"mm/revolution"),(N,500,"revolution / minute")], "millimeter ** 3 / minute"),
    make_example("A milling cutter has 4 teeth, feed 0.1 mm/tooth, width 20 mm, depth 3 mm and speed 400 rpm. Find MRR.", sp.Eq(MRR,width*depth*ft*teeth*N), MRR, [(width,20,"mm"),(depth,3,"mm"),(ft,0.1,"mm/tooth"),(teeth,4,"dimensionless"),(N,400,"revolution / minute")], "millimeter ** 3 / minute"),
    make_example("A 150 mm turning pass uses feed 0.2 mm/rev at 500 rpm. Find cutting time.", sp.Eq(time,length/(f*N)), time, [(length,150,"mm"),(f,0.2,"mm/revolution"),(N,500,"revolution / minute")], "minute"),
    make_example("Taylor tool-life constants are C = 300 m/min and n = 0.25. At 150 m/min, find tool life.", sp.Eq(life,(C/Vc)**(1/exponent)), life, [(C,300,"meter / minute"),(Vc,150,"meter / minute"),(exponent,0.25,"dimensionless")], "minute"),
    make_example("A blanking operation cuts a 100 mm perimeter in 2 mm sheet with shear strength 250 MPa. Find cutting force.", sp.Eq(force,shear*perimeter*thickness), force, [(shear,250e6,"Pa"),(perimeter,0.1,"m"),(thickness,0.002,"m")], "newton"),
    make_example("A casting has volume 0.001 m³, area 0.06 m² and mold constant 4 min/m². Find solidification time (n = 2).", sp.Eq(solid_time,modulus*(volume/area)**2), solid_time, [(modulus,4,"minute / meter ** 2"),(volume,0.001,"m³"),(area,0.06,"m²")], "minute"),
    make_example("A weld uses 20 V, 150 A, 80% efficiency and travel speed 5 mm/s. Find heat input per unit length.", sp.Eq(heat_input,eta*voltage*current/speed), heat_input, [(eta,0.8,"dimensionless"),(voltage,20,"V"),(current,150,"A"),(speed,0.005,"m/s")], "joule / meter"),
    make_example("A printer deposits a 0.4 mm by 0.2 mm bead at 50 mm/s. Find volumetric deposition rate.", sp.Eq(MRR,bead_width*bead_height*speed), MRR, [(bead_width,0.4,"mm"),(bead_height,0.2,"mm"),(speed,50,"mm/s")], "millimeter ** 3 / second"),
]
