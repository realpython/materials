"""Simulate a planet in a circular orbit and save the animation as a GIF."""

import matplotlib.animation
import matplotlib.pyplot as plt
import numpy as np

sampling = 250
R = 50

# Create vector x_ that is linear on cos(x_)
# First create x_ from left to right (-R to +R)
x_ = R * np.cos(np.linspace(-np.pi, 0, sampling))
# And then x_ returns from right to left (+R to R)
x_return = x_[len(x_) - 2 : 0 : -1]

# Calculate y_ using the positive solution when x_ is increasing
y_ = np.sqrt(R**2 - x_**2)
# And the negative solution when x_ is decreasing
y_return = -np.sqrt(R**2 - x_return**2)

x_ = np.concatenate((x_, x_return))
y_ = np.concatenate((y_, y_return))

# Create animation
fig, ax = plt.subplots()
ax.set_aspect("equal")
ax.set_axis_off()

images = []
for x_coord, y_coord in zip(x_, y_):
    img = ax.scatter(x_coord, y_coord, s=250, c="r")
    img2 = ax.scatter(0, 0, s=1000, c="y")
    images.append([img, img2])

animation = matplotlib.animation.ArtistAnimation(
    fig,
    images,
    interval=2.5,
    blit=True,
)
plt.show()

# Export to .gif
writer = matplotlib.animation.PillowWriter(fps=30)
animation.save("orbiting_planet_simulation.gif", writer=writer)
