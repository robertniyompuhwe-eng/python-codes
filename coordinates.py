import numpy as np
print("cylindrical to cartesian ")
rho=float(input("enter rho:"))
phi=float(input("enter angle in degrees:"))
z=float(input("enter z:"))
phi_rad=np.radians(phi)
x=round(rho*np.cos(phi_rad),2)
y=round(rho*np.sin(phi_rad),2)
print(f"the coordinates in cartesian from cylindrical are:({x},{y},{z})")
print(f"the coordinates in cylindrical from cartesian are:({rho},{phi},{z})")








