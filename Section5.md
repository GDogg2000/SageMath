# Section 5:  Course Specific Applications

In this section we'll focus on tasks by subject.  Here we'll try to generate examples of the types of commands an instructor might likely want to employ in their classes.  These tasks might be to generating examples for in-class discussions or might simply be tasks like generating graphs for exams.  I've organized by subject since I thought that might be the easiest ways for an instructor to find what they are looking for.

## Precalculus

### Defining and Graphing Piecewise Functions

SageMath allows you to define piecewise defined functions using the `piecewise` function.  The general command looks like this:

`piecewise( [ (piece #1), (piece #2), ... ])`

> ### Example: Defining and Graphing a Piecewise Function
>> `g = piecewise([((-1,1), x^3+1), ([1,3], -x+3)])`  
>> `print(g)`  
>> `plot( g(x), (x,-1,3), color='purple', thickness=3).show(xmin=-2, xmax=4, ymin=-2, ymax=4)`  

#### The Output:
<p align="center">
  <img src="./Images/Section4Images/section4_pieceWisePlot1.png" alt="plot of a definite integral" width="350">
</p>

#### A Couple of Things to Note:

Because Python requires matching parenthesis, in order to define half-open intervals, you must use [sage.sets.real_set](https://doc.sagemath.org/html/en/reference/sets/sage/sets/real_set.html#module-sage.sets.real_set).

### Example: Piecewise Function using a half-closed interval.
>> `g = piecewise([(RealSet.closed_open(-1,1), x^3+1), ([1,3], -x+3)])`  
>> `print(g)`  
>> `plot( g(x), (x,-1,3), color='purple', thickness=3).show(xmin=-2, xmax=4, ymin=-2, ymax=4)`

#### The Output:
<p align="center">
  <img src="./Images/Section4Images/section4_pieceWisePlot2.png" alt="plot of a definite integral" width="350">
</p>

Notice whent he function is printed, it is showing the domain for the first piece as $[-1,1)$.  Also note that the graph now touches the point $(-1,0)$.

#### Some Things to Note:
1. If we wanted $g$ to be defined for all $x \geq 1$, we could do one of the following:  
>> `g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet.closed_open(1,oo), -x+3)])`  

OR
>> `g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet(x>=1), -x+3)])`  

2.  To evaluate the function at a particular value, we can use typical function notation ( `f(1)` ) OR we can use `f(x=1)`.

### Piecewise Plots with Discontinuities

When you are plotting piecewise functions that have discontinuities, you will likely want to use plot options to make SageMath aware of the discontinuities so that when plotting it doesn't connect points that it shouldn't.  

For example, let's slightly change the definition of $g$ so that there is a dicontinuity at $x = 1$ and let's take a look at the plot if we don't make SageMath award of the discontinuity.

> ### Example:  Plotting a Function Without Taking Discontinuities Into Account
>> ` g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet(x>=1), x-3)])`  
>> `plot( g(x), (x,-1,20), color='purple', thickness=3).show(xmin=-2, xmax=4, ymin=-2, ymax=4)`  

#### The Output:
<p align="center">
  <img src="./Images/Section4Images/section4_pieceWisePlot3.png" alt="plot of a definite integral" width="350">
</p>

It is likely that we don't want to print the vertial line segment at $x=1$.  To fix this, we just need to make sure that SageMath knows that there is a discontinuity at $x=1$. We can let SageMath know about the discontinuities by using `exlude = [...]` as an option in the `plot` command, where `...` is a comma separated list of x-values.

> ### Example:  Plotting a Function Taking Discontinuities Into Account
>> ` g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet(x>=1), x-3)])`  
>> `plot( g(x), (x,-1,20), color='purple', thickness=3, exclude=[1]).show(xmin=-2, xmax=4, ymin=-2, ymax=4)`  

#### The Updated Output:
<p align="center">
  <img src="./Images/Section4Images/section4_pieceWisePlot4.png" alt="plot of a definite integral" width="350">
</p>

### Graphing Functions With Endpoints Clearly Indicated
Let's update our last example to clearing mark endpoints on the graph.

> ### Example:  Adding Endpoints
>> `# Plotting a piece-wise defined function with endpoints clearly marked.`  
>> `# Define the function g and the associated plot`  
>> `g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet(x>=1), x-3)])`  
>> `gPlot = plot( g(x), (x,-1,20), thickness=3, exclude=[1], color = 'blue')`  
>>
>> `# Create a closed endpoint at (-1,0) using the default color.  Note that the default pointsize is too small to be used as an endpoint.`  
>> `p1 = point((-1, 0), pointsize=60)`
>>
>> `# Create an open endpoint at (1,2).  Use zorder = 2 to define the layer level in which to draw.  By default (I think)`  
>> `# the zorder = 1, so z-order of 2 causes the white open circle to be drawn after the curve, thereby making it look`  
>> `# like an open endpoint.  faceted=True and markeredcolor='blue' cause draws a blue outline on the white point.`  
>> `p2 = point((1,2), size=60, color='white', faceted=True, markeredgecolor='blue', zorder=2)`  
>>
>> `# Create a closed endpoint at (1,-2) using the default color.  Note that the default pointsize is too small to be used as an endpoint.`  
>> `p3 = point((1, -2), pointsize=60)`  
>>
>> `# Combine all graphics objects into a single plot that can then be displayed via the .show() method`  
>> `finalPlot = gPlot + p1 + p2 + p3`  
>> `finalPlot.show(xmin=-2, xmax=4, ymin=-2, ymax=4)`  

#### The Output:
<p align="center">
  <img src="./Images/Section4Images/section4_pieceWisePlot5.png" alt="plot of a definite integral" width="350">
</p>

### Labelling Endpoints

You can label endpoints using the `text` command.  Let's update our last example to clearly mark the location of the endpoints on the graph.  Take the code from the last example and add the three point labels.  Then, update the finalPlot so that the point labels are added to the plot.

>  ### Example:  Labelling Points on a Graph
>> `# add endpoint labels`  
>> `p1Label = text('(-1,0)', (-1,.1), horizontal_alignment='right', vertical_alignment='bottom', color='black', zorder=4 )`  
>> `p2Label = text('(1,2)', (1,2.2), color='black', zorder=4 )`  
>> `p3Label = text('(1,-2)', (.8,-1.8), color='black', zorder=4 )`  

>> `# Combine all graphics objects into a single plot that can then be displayed via the .show() method`  
>> `finalPlot = gPlot + p1 + p2 + p3 + p1Label + p2Label + p3Label`  

#### The Updated Output:
<p align="center">
  <img src="./Images/Section4Images/section4_pieceWisePlot6.png" alt="plot of a definite integral" width="350">
</p>

### Controlling Ticmarks on the Axes

Perhaps we'd like to draw a graph only label certain tickmarks on each axis.  Defining a new piecewise function $f$, lets label the axes so that only the important values are marked on the graph.

> ### Example:  Labeling Specific Ticmarks
>> `f = piecewise([(RealSet.closed_open(-2,1), 3*x^2-1), (RealSet(x>=1), -x+3)])`  
>> `fPlot = plot( f(x), (x,-2,20), thickness=3, exclude=[1], color = 'blue', plot_points=800)`  
>> `fPlot.show(xmin=-2, xmax=6, ymin=-4, ymax=12, ticks = [[-2, 1, 3], [-1,2, 11]])`  

By default, ticmarks will be labelled with their values, but you can use `tick_formatter` to add custom labels.  Each label in the tick-formatter goes with the corresponding location specified in ticks.  

For example, try the following:

>> `fPlot.show(xmin=-2, xmax=6, ymin=-4, ymax=12, ticks = [[-2, 1, 3], [-1,2, 11]], tick_formatter=[['A', 'B', 'C'], ['Q', 'R', 'S']])`

You can even embed LaTex into your labels.  Try the following:

>> `fPlot.show(xmin=-2, xmax=6, ymin=-4, ymax=12, ticks = [[-2, 1, 3], [-1,2, 11]], tick_formatter=[['A', '$\\dfrac{B}{2}$', 'C'], ['Q', '$\\theta$', '$\\beta$']])`  

### Multiple Curves on the Same Graph
...

## Calculus

### Computing the Derivative Function and the Derivative at a Point
...

### Computing the Indefinite and Definite Integral
...

### Visualizing the Definite Integral
...

### Plotting Surfaces and Volumes of Revolution
...

<strong>Video: </strong>[revolution_plot3d](https://www.google.com/search?q=How+to+use+implicit_plot3d+in+SageMath&sca_esv=2aeedff93178b226&sxsrf=AKL5yDjyrdzLX5-JtjdW9QUYr5EuWl6xNA%3A1793808245456&ei=dVfratWhG8Xi0PEP68e2kAo&uact=5&oq=How+to+use+implicit_plot3d+in+SageMath&gs_lp=Egxnd3Mtd2l6LXNlcnAiJkhvdyB0byB1c2UgaW1wbGljaXRfcGxvdDNkIGluIFNhZ2VNYXRoMgcQIRgKGKABMgcQIRgKGKABMgcQIRgKGKABMgcQIRgKGKABMgcQIRgKGKABSMVkUM8IWPlicAd4AJABAJgB9gGgAa0fqgEHMjEuMTIuM7gBA8gBAPgBAZgCKqAC2jLCAgoQABhHGNYEGLADwgIOEAAYgAQYigUYkQIYtAfCAgsQABiABBiKBRiRAsICCxAAGIAEGLEDGLQHwgIIEAAYgAQYtAfCAgUQABiABMICCxAAGIAEGIoFGIYDwgIGEAAYFhgewgIIEAAYFhgeGArCAgoQABiABBgNGLQHwgIHEAAYgAQYDcICBhAAGB4YDcICBRAAGO8FwgIIEAAYiQUYogTCAggQABiABBiiBMICBRAhGKsCmAMAiAYBkAYIkgcINy4yNi44LjGgB4i8AbIHCDAuMjYuOC4xuAeXMMIHBzMtMzEuMTHIB4EGgAgB&sclient=gws-wiz-serp#fpstate=ive&vld=cid:4fa9cbc8-65ed-4941-91a3-8392476be8d8_38e39b7a,vid:HFuGxht7U40,st:403)   

### Computing Dot and Cross Products.  Plotting Vectors and Planes.
You can compute a dot product with ...
You can compute a cross product with ...
In the following example, we'll vectors v and w along with the plane that is parallel to those two vectors.  Additionally, we'll compute the vector perpendicular to v and w and add it to the plot.

<strong>Video: </strong>[Demonstration of this Example](https://www.youtube.com/watch?v=6MT-FghKbYc)


## Linear Algebra

???

## Differential Equations

???
