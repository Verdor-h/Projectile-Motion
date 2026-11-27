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


x = u * math.cos(theta_radian) * t + 2

y = ((u * math.sin(theta_radian)) * t) + ((1/2) * (-g) * (t**2)) + 1.5



plt.plot(x,y)
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")
plt.title("Projectile Motion")

x_Hoop = [20,24]
y_Hoop = [4.4,4.4]

plt.plot(x_Hoop,y_Hoop)


plt.ylim(0,10)
plt.xlim(0,35)
plt.grid(True)

plt.show()

y = np.abs(y - 3.05)<0.1
win = False

for i in range(100):
    test_x = x[i]
    test_y = y[i]

    if (21<=test_x<=23) & (test_y == True):
        win = True
        break

if win:
    print("you won")
else:
    print("You loose")
