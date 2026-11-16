# Section 3:  Graphing in Sage

The following example demonstrates combining plots, labeling the axes, adding a legend, and using color and thickness.

>### Example:
>>  1. `p1 = plot(sin(pi*x), -pi, pi, legend_label='f(x) = sin($\\pi$x)', color='red')`  
>>  2. `p1.axes_labels(['x', 'y'])  # add axes labels`   
>>  3. `p2 = plot(cos(pi*x),-pi,pi, legend_label='g(x)=cos($\\pi$x)', color='green', thickness = 1.5)`
>>  4. `finalPlot = p1 + p2`
>>  5. `finalPlot.show(legend_loc='upper left')`   

The graph produced by executing the code above is:  
<p align="center">
  <img src="./Images/Section3Images/section3_combinedSineAndCosineCurve.png" alt="Multiple graphs on single axes" width="350">
</p>

## Plot Drawing Order

Note that when multiple plots are combined, the plots are drawn in the order that the appear.  Thus, for example, in the plot above the red plot is drawn first and then the green plot is drawn second and is drawn on top of the previous plots.

## Gridlines and Graph Frames

The way your axes look and are labelled are controlled primarily via the `gridlines` and `frame` option. For gridlines, the basic options are "major", "minor", or "False".  For the frame option, the choices are "True" or "False".  For both of these options, there is a default option, so one may omit specifying an option if the default look is sufficient.  So that we can get a feel for the different options, here are the 6 possibilities that are obtainable by choosing the different possibilities for these options:

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = "major", frame = False, legend_label = 'Plot 1')`  

<p align="center">
  <img src="./Images/Section3Images/section3_plot1.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = 'minor', frame = True, legend_label = 'Plot 2')`  

<p align="center">
  <img src="./Images/Section3Images/section3_plot2.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = True, frame = True, legend_label = 'Plot 3')`  

<p align="center">
  <img src="./Images/Section3Images/section3_plot3.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = 'minor', frame = False, legend_label = 'Plot 4')`  

<p align="center">
  <img src="./Images/Section3Images/section3_plot4.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = False, frame = False, legend_label = 'Plot 5')`  

<p align="center">
  <img src="./Images/Section3Images/section3_plot5.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = False, frame =True, legend_label = 'Plot 6')`  

<p align="center">
  <img src="./Images/Section3Images/section3_plot6.png" alt="grindlines = major, frame = false" width="350">
</p>

For more control, another option for gridlines is `gridlines = [x_list, y_list]`.  Using the python function function `range(...)` to generate lists is especially useful.  Here are some examples without images that you can experiment with on your own:

> ### Example 1:
> * Draw x-gridlines from 0 to 7.  
> * Draw y-gridlines at -1, -.5, .5, 1. 
>> 
>> `plot( sin(x), -2*pi, 2*pi, gridlines = [range(7), [-1,-.5,.5,1]])`

> ### Example 2:
> * Draw x-gridlines from -6 to 6 with step-size = 2.  
> * Draw y-gridlines at -1, -.5, .5, 1. 
>> 
>> `plot( sin(x), -2*pi, 2*pi, gridlines = [range(-6, 6, 2), [-1,-.5,.5,1]])`

A couple of things to note about the `range` function:
1.  It technically returns an object of type *range* which in some situations will automatically be converted to a list (as happens in this case).
2.  The function is overloaded with either 1, 2, or 3 parameters.  In **all** cases, the three parameters must be integers.  Thus, a decimal value step-size in not possible.

In order to use a decimal value for start, stop, or step-size, one must use the `arange` function that is part of the NumpPy package.  `arange` works just like range with 3 notable exceptions.
1.  To use the NumPy package, you must first import the package by executing the command `import numpy`.
2.  `arange` can take decimal parameters in addition to integer parameters.
3.  `arange` returns an object of type `ndarray` that is **not** automatically cast as a list.  So, if you want to use this command to generate a list, you must explicitly cast the return value using the `list(...)` function.  The following example demonstrates how to use:

> ### Example 3 (Gridlines at Decimal Values):
> * Draw x-gridlines from -6 to 6 with step-size = 2.  
> * Draw y-gridlines from -1 to 1 with step-size = 0.25.
>> `import numpy`
>> `plot( sin(x), -2*pi, 2*pi, gridlines = [range(-7, 7, 1), list( numpy.arange(-2,2,.25) ) ])`

> Example 4 (Gridlines at Decimal Values):
> * Draw x-gridlines from $-2\pi$ to $2\pi$ with step-size = $\pi/6$.  
> * Draw y-gridlines from -1 to 1 with step-size = 0.25.
>>  `# assume numpy is already imported`  
>>   `plot( sin(x), -2*pi, 2*pi, gridlines = [range(-7, 7, 1), list( numpy.arange(-2,2,.25) ) ])`

## Tickmark Labeling

If you notice in the previous examples, the tickmark labeling did not coincide with the placement of the gridlines.  You can control wich tickmarks are labeled via the `ticks` option.  The `ticks` option accepts a list with two elements: `ticks = [x_list, y_list]`.  For the lists, the following 3 options are allowed:
* **none:** let SageMath decide
* **single number:** place tickmarks at regular intervals
* **list:** place tickmarks at specified values 

> ### Example 4 (Gridlines at Decimal Values):
> * Draw x-tickmarks from $-2\pi$ to $2\pi$ with step-size = $\pi/6$.  
> * Draw y-tickmarks from -1 to 1 with step-size = 0.25.
> * Draw gridlines at tickmarks.
>>  `# assume numpy is already imported`  
>>   `plot( sin(x), -2*pi, 2*pi, gridlines = [range(-7, 7, 1), list( numpy.arange(-2,2,.25) ) ])`

##  Simple Graphs That Produce Error Messages and Possible Fixes
Consider what you would assume to be a simple plot:  

> `plot(x^(1/3),(x,-5,5))` 

When the above code is executed, a graph is drawn only for $x>0$ and an error message is output.  The problem is that for negative values of $x$, there are complex roots and SageMath is complaining that those cannot be graphed.  In general, if you try to plot functions that produce complex values at a given value of $x$, no point will be plotted for those $x$ values and an error message will be output to the screen.



One solution is to use the built-in function real_nth_root.  For $x^{(1/3)}$ this works perfectly:  

> `plot(real_nth_root(x,3),(x,-5,5))`  

But now consider the following plot:

> `plot(x^(1/2), (x,-5,5) )`

Once again, the graph is only drawn for $x>0$ and an error message is output, but this typing `plot(real_nth_root(x,2), (x,-5,5) )` doesn't fix the issue.  In this case, the problem is that there are no real values of $y$ when $x$ is negative.  In this case, you really need to understand that the domain is $x>=0$ and use plot-options if you want your axes to show negative values of $x$.  In this case, we might do something like the following:

> `p=plot(x^(1/2), (x,0,5))`  
> `p.show(xmin=-2, xmax=5, ymin=-1,ymax=3)`  
In general, when graphing functions that are undefined at certain $x$ values, SageMath will not suppress the warning messages.  You may choose to ignore the warning message, but take this as a sign that you might need to think a little more deeply about the function that you are graphing.


## Adding Arrows and Text to Label Graph Features

The `text` command can be used to add text to a plot and the `arrow` command can be used to draw an arrow in a plot.  In the following example, we draw a curve, mark a point, and draw an arrow pointing to the point with a some text to describe the point.

> ### Example:  Annotating a Graph
>> `tangentLine = plot( 2*x, -2,2, gridlines = 'minor')`   
>> `curve = plot(x^2 + 1, -2, 2)
>> `bigDot = point( (1, 2), size = 60)`  
>> `theArrow = arrow( (.2, 2.8), (.9, 2.1) )`  
>> `theLabel = text( '$f(x)=x^2 + 1$ and tangen line at $(1,2)$.', (.5, -2.75), fontsize = 15)`  
>> `combinedImage = tangentLine + curve + bigDot + theArrow + theLabel`  
>> `combinedImage.show()`  

In the example above, where theLine is defined, note that we can embed LaTex within the text string by enclosind text within an opening $ and closing $ symbol.

Another common graphing task is to draw a graphical representation of a definite integral.  The following example, using the `fill` command shows how this can be done:

> ## Example: Graphical Representation of a Definite Integral
>> `f(x) = -1 + sqrt(x)`  # define function to be graphed
>> `pText = text('$\\int_0^2 (-1 +\\sqrt{x}) \\, dx$', (.5, .3), fontsize = 20)`   #text label 
>> `pImage = plot( f(x), 0, 2, fill=True)`  
>> `finalPlot = pText + pImage`  
>> `finalPlot.show()`  

<p align="center">
  <img src="./Images/Section3Images/section3_integralPlot.png" alt="plot of a definite integral" width="350">
</p>

## Dotted and Dashed Lines Using `linestyle` Option

There are 5 different linstyle options in SageMath that can be accessed by either its symbol or by its name:

* `'-'` or `'solid'` -- solid line (default)
* `'``'` or `dashed` -- dashed line
* `-.`' or `dash dot` -- dash-dot line
* `':`' or `dotted` -- dotted line
* `"None"` or `""` -- invisible line (invisible)

The linestyle option can be used in the `plot` function along with other functions like `line` and `circle`.  To see what these various linestyles look like, try the following:

> ### Example:  Using Option `linestyle`
>>  `p1 = plot(x^2, -2,2, gridlines = "major", color="red")`  
>> `p2 = plot(x^3, -2,2, color = "blue", linestyle="-")`  
>> `p3 = plot(x^4, -2,2, color = "green", linestyle="-.")`  
>> `p4 = plot(x^5, -2,2, color = "purple", linestyle=":")`  
>> `p5 = plot(x^6, -2,2, color = "orange", linestyle="--")`  
>> `finalPlot = p1+p2+p3+p4+p5`  
>> `finalPlot.show(xmin=0, xmax = 1.2, ymin=-.2, ymax=3, title="Using `linestyle`")`  

<p align="center">
  <img src="./Images/Section3Images/section3_lineStylePlot.png" alt="plot of a definite integral" width="400">
</p>

## Polar Plots

To graph a polar function in SageMath, use the command `polar_plot`.  Here is the perhaps the simplest form of using this function:

> ### Example: `polar_plot`
>> `var("theta")`  
>>  `polar_plot( 2*cos(5*theta), (theta, 0, 2*pi))`  

Some plots require a large number of points to be plotted in order to look good.  By default, 200 points are used.  To change that, use the `plot_points` option.

> ### Example: Specifying # of Points to Plot
>> `polar_plot( exp(theta/10), (theta, -2*pi, 2*pi), plot_points=10_000)`

## Graphing Implicit Functions

We can graph implicity functions like $(x-1)^2 + (y-2)^2=9$ using the function `implicit_plot`.

> ### Example: Graphing an Implicit Function
>>  `var("y")`  
>>  `implicit_plot( (x-1)^2+(y-2)^2 == 9,(x,-4,5) , (y,-2,6), gridlines="minor", axes=True, title="$(x-1)^2 + (y-2)^2=9$" )`  

Try removing the `axes=True` argument in the command above to see the effect.  By default, the axes in an `implicit_plot` are not shown in SageMath.

Note that in are regular 2-D plots, we would typically type something like `plot(2*x, -3,3)`.  This is a short-hand option that SageMath understands, but it is also acceptable to type `plot(2*x, (x,-3,3))`, which one might prefer since it makes the syntax more consistent across different types of plots.

## Countour Plots & Density Plots

### Contour Plots

Sage can graph contour plots.  The simplest form of the command is:
>>  `countour_plot( f(x,y), (x, x_min, x_max), (y, y_min, y_max))`  

By default, the number of contours drawn will be about 5, but the user can control either the number of contours drawn or pass in a list of the specific contours to draw.  The examples below demonstrate this along with some of the other options that are typically adjusted.

> ### Countour Plot Examples:

>> `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10))` &emsp; <span style="color:green"># default contour_plot

>> `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), fill = False, labels=True)` &emsp; <span style="color:green"># remove shading, add countour labels

>> `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), fill = False, labels=True, axes = True)` &emsp; <span style="color:green"># add axes

>> `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), fill = False, labels=True, axes = True, contours=20)` &emsp; <span style="color:green"># specify that 20 contours be drawn

>>  `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), fill = False, labels=True, axes = True, contours=[-85, -73, -40, -10, 5, 23, 55, 78, 92])` &emsp; <span style="color:green"># specify the contour values via a list

>> `contourList = list( range(-90, 91, 10) )`  &emsp; <span style="color:green">#create a list of contours
>> `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), fill = False, labels=True, axes = True, contours=contourList)` &emsp; <span style="color:green">#use create contour list in plot

Note in the last example, we specified the upper value in the range function as 91.  That is because the upper value in the range function is not included, so if we wanted a contour drawn at 90 we needed the upper bound to be greater than 90.

### Adding Color To Contour Plots

You can add color to a contourplot by using the `cmap` parameter.  Additionally, you can add a color key next to the plot so that a graph reader will know which colors correspond to which values.

### Examples: Using cmap

To add color to your contour plot, set the cmap value parameter to either a predefined color maps or a list of rgb 3-tuple of floats in the interval [0, 1.0].   

>> **Example #1:**  
>> `sorted(colormaps)` # output a sorted list of color maps

>>  **Example #2:**  
>>  `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), cmap='coolwarm')`

>>  **Example #3:  Add a Color Key**  
>>  `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), cmap='coolwarm', colorbar=True)`  

>>  **Example #4:  Add Contour Labels to a Shaded Plot**  
>>  `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), cmap='cividis', labels=True)`  

>>  **Example #5:  Remove Shading, but Keep Colors**   
>>  `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), cmap='hsv', fill = False, labels=True)`  

>>  **Example #6:  Using a List of rgb 3-Tuples**  
>>  `contour_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), cmap=[(1,.5,.5), (.9,.4,.6), (.8,.3,.7), (.7, .2, .8), (.6, .2, .8), (.5, .1, .9), (.4, 0, 1)],  labels=True, label_colors = "black", colorbar=True)`  

### Density Plots

Drawing density plots in SageMath is very similar to drawing a contour plot.  The simplest form of the command is:

>>  `density_plot( f(x,y), (x, x_min, x_max), (y, y_min, y_max))` 

A countour-plot will change color/shade discretely at the contour values whereas the density plot changes colors in a continuous fashion.  The two images below allow you to compare:


| A Contour Plot | A Density Plot |
| :---: | :---: |
| ![A Contour Plot](./Images/Section3Images/section3_contourPlotImage.png) | ![A Density Plot](./Images/Section3Images/section3_densityPlotImage.png) |

You an get a nice picture by combining a density plot with a contour plot.  In the example below, we add black contour lines to the density plot image.

>> `p1 = density_plot(x^2 - y^2, (x, -10, 10), (y, -10,10), cmap = 'spring')`  
>> `p2 = contour_plot(x^2 - y^2, (x,-10,10), (y,-10,10), cmap=['black'], fill=False)`   
>> `plot(p1+p2)`  

<p align="center">
  <img src="./Images/Section3Images/section3_densityPlotWithContours.png" alt="plot of a definite integral" width="400">
</p>

## Other Types Of Plots

Parametric Equations can be graphed using the `parametric_plot` command.  Here are some examples you can try:

>  ### Example:  Parametric Plot
>> `var("y t")`  
>> `f(t) = sin(2*t)`  
>> `g(t) = sin(3*t)`  
>>   
>> `parametric_plot( (f(t), g(t)),(t, 0, 2*pi), color="purple", thickness=3)`

You can draw a vector field using the `plot_vector_field` command.  For example, suppose we wanted to graph the vector field for the following vector-valued function:  
$$\vec{f}(x, y) = \begin{bmatrix} \sin x \\ \cos x \end{bmatrix}$$


> ### Example: Vector Field
>>>   `plot_vector_field( (sin(x), cos(x)), (x,-10,10), (y,-10,10), plot_points = 30)`  

In the example above, note that the `plot_points` option is the number of points to plot on each row and each column of the plot.  As a reminder, to get more information on what options are available, you can execute the command `help( plot_vector_field)`.  Also note that in the plot produced, the length of the arrows drawn is a rough representation of the magnitude of that vector.

In order to help visualize a function of two variables, you might want to combine a contour plot along with a vector field plot.  For example, suppose we wanted to visualize 
$$f(x,y) = cos(x)-2sin(y)$$
>### Example: Combining a Vector Field With a Contour Plot
>> `f(x,y)=cos(x)-2*sin(y)`   
>> `gradient = derivative( f )`  
>> `p1 = plot_vector_field( gradient, (x,-5,5), (y,-5,5))`  
>> `p2 = contour_plot( f(x,y), (x,-5,5),(y,-5,5), fill=False, cmap='winter')`  
>> `show(p1 + p2)`  

## Log-Log and Semi-Log Plots

Sage allows you to plot on log-log and semi-log graph paper.  See the following examples:

> ### Example:  Log-Log and Semi-Log Plots
>> <span style="color:green">// plot drawn on standard graph-paper    
>>  `plot(x^4, (x, 1, 15), gridlines="minor") + scatter_plot( [(2,16), (3, 81), (5, 625), (10, 10_000) ], facecolor='red')`  

>>  <span style="color:green">// plot drawn on standard log-log graph paper    
>>  `plot_loglog(x^4, (x, 1, 15), gridlines="minor") + scatter_plot( [(2,16), (3, 81), (5, 625), (10, 10_000) ], facecolor='red')`   

>>  <span style="color:green">// Only scale the x-axis
>>  `plot_semilogx(x^4, (x, 1, 15), gridlines="minor") + scatter_plot( [(2,16), (3, 81), (5, 625), (10, 10_000) ], facecolor='red')`   

>> <span style="color:green">// Only scale the y-axis    
>> `plot_semilogy(x^4, (x, 1, 15), gridlines="minor") + scatter_plot( [(2,16), (3, 81), (5, 625), (10, 10_000) ], facecolor='red')`










