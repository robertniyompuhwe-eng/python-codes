import numpy as np
import matplotlib.pyplot as plt
Qmax=5 *10**-6
omega=100*np.pi
t=2*np.pi/omega
t1=np.linspace(0,2*t,1000)
q=Qmax*np.sin(omega*t1)
plt.plot(t1,q)
plt.grid()
plt.show()

