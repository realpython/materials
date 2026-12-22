# Section: Coordinates Systems: Map Data Values to 2D Space

from plotnine import aes, coord_flip, geom_bar, ggplot
from plotnine.data import mpg

(ggplot(mpg) + aes(x="class") + geom_bar()).show()
(ggplot(mpg) + aes(x="class") + geom_bar() + coord_flip()).show()
