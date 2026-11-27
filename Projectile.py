import numpy as np
import matplotlib.pyplot as plt
import math 

g = 9.8
a = 0
u = int(input("Enter Initial Velocity: "))
theta = int(input("Enter Angle: "))
theta_radian = math.radians(theta)

flight_Time = (2 * u * math.sin(theta_radian))/g

t = np.linspace(0,flight_Time,100)


x = u * math.cos(theta_radian) * t

y = ((u * math.sin(theta_radian)) * t) + ((1/2) * (-g) * (t**2))


plt.plot(x,y)
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")
plt.title("Projectile Motion")

plt.show()