# Section: Plotting Data Using Python and ggplot

from plotnine import aes, geom_bar, geom_point, ggplot
from plotnine.data import mpg

# Data: The Source of Information
print(mpg)
ggplot(mpg).show()

# Aesthetics: Define Variables for Each Axis
(ggplot(mpg) + aes(x="class", y="hwy")).show()

# Geometric Objects: Choose Different Plot Types
(ggplot(mpg) + aes(x="class", y="hwy") + geom_point()).show()
(ggplot(mpg) + aes(x="class") + geom_bar()).show()
