# Two starts in one graph

The animation rotates a fixed nine-vertex example with two outgoing arrows at every vertex above 1. Arrows point toward smaller labels. The two arrows from 2 to 1 share a line. Reachability from each start is kept in the same graph. The two sets have seven vertices each, and the union contains nine. Five vertices are reached from both.

[Animated guide](guide.gif) · [Offline viewer](explore.html). Download the HTML and open it locally to select each set, rotate the graph, and explore the limiting function for illustrative positive gamma inputs. The finite example illustrates inclusion–exclusion and does not estimate the two limiting amplitudes.

To reproduce both files using Python, Pillow and an installed TrueType font, run

~~~sh
python3 figures/make_guide.py --font /path/to/font.ttf
~~~
