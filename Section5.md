# Section 5:  Course Specific Applications -- Precalculus through Integral Calculus

In this section we'll focus on tasks by subject.  Here we'll try to generate examples of the types of commands an instructor might likely want to employ in their classes, tasks like generating examples, graphs for exams, etc.  I've organized by subject since that is likely the easiest way for an instructor to find what they are looking for.  Also note that many of the tasks described here may show up in earlier sections, but I thought circling back with a review is helpful.

## Precalculus

### Defining Expressions vs. Defining Functions

In Sage, we can define an expression as follows:

```python
f = x^3 - 4*x
```

This binds the expression $x^3 - 4x$ to the variable $f$.  Then, we can evaluate the expression as follows:

```python
f    # evaluates to x^3-4*x
f + (x^3+10*x)    # evaluates to 2*x^3+6*x
f(x=2)    # evaluates to 0
f(x=pi)    # evaluates to pi^3 - 4*pi
f(x=pi).n()    # evaluates to 18.4399...
```

Essentially, when you type `f = x^3 - 4*x`, $f$ becomes an alias for the expression $x^3 - 4x$ and $f$ can be used in place of typing $x^3 - 4x$.

Similarly, but different, we can define the function $f(x) = x^3 -4x$ as follows:

```python
f(x) = x^3 - 4*x
```

When we do this, we are defining the mapping $x \mapsto x^3 - 4x$.  In other words, $f$ becomes equal to the mapping object.  When we define a function in this manner, we are able to use the usual function notation.

```python
f(x) = x^3 - 4*x    # define the function f
f        # evaluates to x --> x^3 - 4*x
f(2)    # evaluates to 0
f(x) + (x^3 + 10*x)    # evaluates to 2*x^3 + 6*x
f + (x^3 + 10*x)    # evaluates to x |--> 2*x^3 + 6*x
```


### Defining and Graphing Piecewise Functions

SageMath allows you to define piecewise defined functions using the `piecewise` function.  The general command looks like this:

```python
piecewise( [ (piece #1), (piece #2), ... ])
```

#### Example: Defining and Graphing a Piecewise Function

```python
g = piecewise([((-1,1), x^3+1), ([1,3], -x+3)])
print(g)
plot( g(x), (x,-1,3), color='purple', thickness=3).show(xmin=-2, xmax=4, ymin=-2, ymax=4)
```

#### The Output:
<p align="center">
  <img src="./Images/Section5Images/section5_pieceWisePlot1.png" alt="Graph of the piecewise function g on open and closed intervals from -1 to 3" width="350">
</p>

#### A Couple of Things to Note:

Because Python requires matching parentheses, in order to define half-open intervals, you must use [sage.sets.real_set](https://doc.sagemath.org/html/en/reference/sets/sage/sets/real_set.html#module-sage.sets.real_set).

#### Example: Piecewise Function using a half-closed interval.

```python
g = piecewise([(RealSet.closed_open(-1,1), x^3+1), ([1,3], -x+3)])
print(g)
plot( g(x), (x,-1,3), color='purple', thickness=3).show(xmin=-2, xmax=4, ymin=-2, ymax=4)
```

#### The Output:
<p align="center">
  <img src="./Images/Section5Images/section5_pieceWisePlot2.png" alt="Graph of g with the first piece defined on the half-open interval from -1 to 1, including -1" width="350">
</p>

Notice when the function is printed, it is showing the domain for the first piece as $[-1,1)$.  Also note that the graph now touches the point $(-1,0)$.

#### Some Things to Note:
1. If we wanted $g$ to be defined for all $x \geq 1$, we could do one of the following:  

   ```python
   g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet.closed_open(1,oo), -x+3)])
   ```

   OR

   ```python
   g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet(x>=1), -x+3)])
   ```

2.  To evaluate the function at a particular value, we can use typical function notation ( `g(1)` ) OR we can use `g(x=1)`.

### Piecewise Plots with Discontinuities

When you are plotting piecewise functions that have discontinuities, you will likely want to use plot options to make SageMath aware of the discontinuities so that when plotting it doesn't connect points that it shouldn't.  

For example, let's slightly change the definition of $g$ so that there is a discontinuity at $x = 1$ and let's take a look at the plot if we don't make SageMath aware of the discontinuity.

#### Example:  Plotting a Function Without Taking Discontinuities Into Account

```python
g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet(x>=1), x-3)])
plot( g(x), (x,-1,20), color='purple', thickness=3).show(xmin=-2, xmax=4, ymin=-2, ymax=4)
```

#### The Output:
<p align="center">
  <img src="./Images/Section5Images/section5_pieceWisePlot3.png" alt="Graph of a discontinuous piecewise function with an unwanted vertical segment at x = 1" width="350">
</p>

It is likely that we don't want to print the vertical line segment at $x=1$.  To fix this, we just need to make sure that SageMath knows that there is a discontinuity at $x=1$. We can let SageMath know about the discontinuities by using `exclude = [...]` as an option in the `plot` command, where `...` is a comma separated list of x-values.

#### Example:  Plotting a Function Taking Discontinuities Into Account

```python
g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet(x>=1), x-3)])
plot( g(x), (x,-1,20), color='purple', thickness=3, exclude=[1]).show(xmin=-2, xmax=4, ymin=-2, ymax=4)
```

#### The Updated Output:
<p align="center">
  <img src="./Images/Section5Images/section5_pieceWisePlot4.png" alt="Graph of the discontinuous piecewise function without the vertical segment at x = 1" width="350">
</p>

### Graphing Functions With Endpoints Clearly Indicated
Let's update our last example to clearly mark endpoints on the graph.

#### Example:  Adding Endpoints

```python
# Plotting a piece-wise defined function with endpoints clearly marked.
# Define the function g and the associated plot
g = piecewise([(RealSet.closed_open(-1,1), x^3+1), (RealSet(x>=1), x-3)])
gPlot = plot( g(x), (x,-1,20), thickness=3, exclude=[1], color = 'blue')

# Create a closed endpoint at (-1,0) using the default color.  Note that the default pointsize is too small to be used as an endpoint.
p1 = point((-1, 0), pointsize=60)

# Create an open endpoint at (1,2).  Use zorder = 2 to define the layer level in which to draw.  By default (I think)
# the zorder = 1, so z-order of 2 causes the white open circle to be drawn after the curve, thereby making it look
# like an open endpoint.  faceted=True and markeredgecolor='blue' draws a blue outline on the white point.
p2 = point((1,2), size=60, color='white', faceted=True, markeredgecolor='blue', zorder=2)

# Create a closed endpoint at (1,-2) using the default color.  Note that the default pointsize is too small to be used as an endpoint.
p3 = point((1, -2), pointsize=60)

# Combine all graphics objects into a single plot that can then be displayed via the .show() method
finalPlot = gPlot + p1 + p2 + p3
finalPlot.show(xmin=-2, xmax=4, ymin=-2, ymax=4)
```

#### The Output:
<p align="center">
  <img src="./Images/Section5Images/section5_pieceWisePlot5.png" alt="Piecewise graph with closed endpoints at (-1,0) and (1,-2) and an open endpoint at (1,2)" width="350">
</p>

### Labeling Endpoints

You can label endpoints using the `text` command.  Let's update our last example to clearly mark the location of the endpoints on the graph.  Take the code from the last example and add the three point labels.  Then, update the finalPlot so that the point labels are added to the plot.

#### Example:  Labeling Points on a Graph

```python
# add endpoint labels
p1Label = text('(-1,0)', (-1,.1), horizontal_alignment='right', vertical_alignment='bottom', color='black', zorder=4 )
p2Label = text('(1,2)', (1,2.2), color='black', zorder=4 )
p3Label = text('(1,-2)', (.8,-1.8), color='black', zorder=4 )

# Combine all graphics objects into a single plot that can then be displayed via the .show() method
finalPlot = gPlot + p1 + p2 + p3 + p1Label + p2Label + p3Label
```

#### The Updated Output:
<p align="center">
  <img src="./Images/Section5Images/section5_pieceWisePlot6.png" alt="Piecewise graph with endpoints labeled (-1,0), (1,2) and (1,-2)" width="350">
</p>

### Controlling Tickmarks on the Axes

Perhaps we'd like to draw a graph and only label certain tickmarks on each axis.  Defining a new piecewise function $f$, let's label the axes so that only the important values are marked on the graph.

#### Example:  Labeling Specific Tickmarks

```python
f = piecewise([(RealSet.closed_open(-2,1), 3*x^2-1), (RealSet(x>=1), -x+3)])
fPlot = plot( f(x), (x,-2,20), thickness=3, exclude=[1], color = 'blue', plot_points=800)
fPlot.show(xmin=-2, xmax=6, ymin=-4, ymax=12, ticks = [[-2, 1, 3], [-1,2, 11]])
```

By default, tickmarks will be labelled with their values, but you can use `tick_formatter` to add custom labels.  Each label in the tick-formatter goes with the corresponding location specified in ticks.  

For example, try the following:

```python
fPlot.show(xmin=-2, xmax=6, ymin=-4, ymax=12, ticks = [[-2, 1, 3], [-1,2, 11]], tick_formatter=[['A', 'B', 'C'], ['Q', 'R', 'S']])
```

You can even embed LaTeX into your labels.  Try the following:

```python
fPlot.show(xmin=-2, xmax=6, ymin=-4, ymax=12, ticks = [[-2, 1, 3], [-1,2, 11]], tick_formatter=[['A', '$\\dfrac{B}{2}$', 'C'], ['Q', '$\\theta$', '$\\beta$']])
```

## Differential and Integral Calculus

In this section, we'll take a look at many commands/capabilities that are useful in Calculus I and II.

### Computing the Derivative Function and the Derivative at a Point
To compute the derivative of a function, use `diff()` or `derivative()`, which is the same function.  You can call it as either a function or a method and the derivative may be applied to either a function or an expression.  When `diff` is applied to an expression, the result is an expression.  When `diff` is applied to a callable function, the result is a callable function.

#### Examples:

In the following examples, we are applying the derivative to the expression $f$.  Notice that the result is an expression.

```python
f = x^3 - sin(x)
diff(f, x)    # output is 3*x^2 - cos(x).  Note: the x may be omitted since there is only 1 variable
diff(f, x, 2)    #2nd derivative -- output is 6*x + sin(x)
f.diff()    # applying diff as a method.  output is 3*x^2 - cos(x)
```

In the following examples, we apply the derivative to the callable function $f$.  Note that the result is a callable function.  Here we are using `derivative` which is equivalent to using `diff`.  It doesn't matter which function name you use since `diff` is simply a short-hand alias for `derivative`.

```python
f(x)= x^2+7*x
derivative(f,x)    #output is callable function x |--> 2*x+7
derivative(f(x), x)    #output is the expression 2*x+7
derivative(f,x)(3)    #output is 13  (i.e. f'(3))

#derivative(f(x),x)(3)    #error - since f(x) is an expression, the result is not a callable function

derivative(f(x),x)(x=3)    #output is 13  (i.e. f'(x) evaluated at x = 3)
```

To compute the derivative at a point, you just evaluate the derivative either at the time of computation or after the fact.

#### Example:  Derivative at A Point, $f$ Defined as an Expression

```python
f=x^2+7*x
diff(f,x)    # produces the expression 2*x + 7
diff(f,x)(x=3)    # f'(3): result == 13.
```

#### Example:  Derivative at a Point, $f$ Defined as a Function

```python
f(x)=x^3-7*x
diff(f, x)    # produces the mapping x |--> 3*x^2 - 7
diff(f, x)(2)    # f'(2):  result == 5
diff( f(x),x)    # produces the expression 3*x^2 - 7

diff( f(x),x)(2)    # this produces an error since diff( f(x),x) is not a mappable function
diff( f(x),x)(x=2)    # this does work

# Take the derivative of a function and assign it to a new mapping.
f(x)=x^3-7*x
fPrime(x)=diff(f, x)    # Assign a mapping to fPrime
fPrime    # evaluates to x |--> 3*x^2 - 7
fPrime(2)    # evaluates to 5
```


### Computing the Indefinite and Definite Integral

Recall that in Sage, you can integrate by using `integral()` (also `integrate()` or `.integrate()`).

#### Example:  Basic Indefinite Integral

```python
f=x*exp(x)
integral(f,x)    # result is (x-1)*exp(x)
integrate(f,x)    # same thing
f.integrate(x)    # same thing
```

Note that Sage does not add the `+C`.  Note that in the above example, $f$ was defined as an expression and we can evaluate that expression in the usual way.  For example, if we wanted to evaluate the result at $x=2$, we could have typed:

```python
integral(f,x)(x=2)    # result is e^2
```

If we instead had defined $f$ as a callable function, the result would have been a callable function.  One implication of this is that evaluating the result at a particular $x$ value takes on a slightly different form.

```python
f(x)=x*exp(x)    # defining a callable function
integrate(f,x)    # result is x |--> (x - 1)*e^x
integrate(f,x)(2)    # evaluate using function notation.  Result is e^2
integrate(f,x)(x=2)    # This still works.  Result is e^2
```

To compute a definite integral, we use the same command, and add the limits of integration as two additional arguments.  For example, to compute $\int_1^3 x^2 \, dx$, you would type `integral(x^2,x,1,3)`.  The following example demonstrates the use of the definite integral along with the `print` and `show` command.  Additionally, the example makes use of the option `hold`, which when set to `True` holds back the computation, allowing you to display an unevaluated integral.

#### Example: Definite Integrals, `print`, `show`, `hold = True`, `.unhold()`

```python
I = integral(x^2, x, 1, 3, hold = True)
print(I)
show(I)
print(I == I.unhold())
show(I == I.unhold())
```

When the above code is executed the output is:

> integrate(x^2, x, 1, 3)  
> $\int_1^3 x^2 \, dx$  
> integrate(x^2, x, 1, 3) == (26/3)
> $\int_1^3 x^2 \, dx = \left( \frac{26}{3} \right)$

Very briefly, `print` is plain Python and outputs text, whereas `show` is Sage and outputs a rendered object: typeset math, plots, tables, etc.  

### Numerical Integrals

If Sage cannot find a closed form, it returns the integral unevaluated.  Recall that `numerical_integral` can be used in such cases to find an approximate value of the integral and an error estimate.  `numerical_integral` can also be used when you'd rather just have a decimal approximation of a definite integral.

#### Numerical Integration

```python
integral(sin(x^2) / log(x), x, 2, 5)   # stays as integral(...)
numerical_integral(sin(x^2) / log(x), 2, 5)    # result: (-0.3299634883545449, 1.9167657595821458e-14)
```

The result of `numerical_integral` is a tuple: the first number is the approximate value of the definite integral, and the second number is the approximate error.  You can grab either of those two values using array indexing ( [] ).

For example:

```python
I = integral(sin(x^2) / log(x), x, 2, 5, hold=True)
result = numerical_integral(sin(x^2)/log(x),2,5)[0]    # the value of the integral is at index 0
show( I == result )
```

The output when the above code is executed is:

> $\int_2^5 \frac{sin(x^2)}{log(x)} \, dx = \left(-0.3299634883545449 \right)$

In the above output, an equal sign is placed between the two expressions, which is a bit of an overstatement.  If you would like to instead put an $\approx$ between the two expressions, you can build a LaTeX expression as an argument to the `show` command.  

Also, an alternative to `numerical_integral` is `.n()`, short for `numerical_approx()`.  `numerical_approx()` works on any symbolic expression and means give me a decimal approximation.  When `.n()` is applied to a held integral (or any integral), it will produce a decimal approximation of that integral.  

So, we can add the $\approx$ and clean up the code a little by using `.n()` instead of `numerical_integral`.  

When you execute the following code:

```python
I = integral(sin(x^2)/log(x), x, 2, 5, hold=True)
show( LatexExpr(latex(I) + r" \approx " + latex(I.n()) ))
```


The output is:

> $\int_2^5 \dfrac{sin(x^2)}{log(x)} \, dx \approx -0.3299634883545449$


### Visualizing the Definite Integral

If you recall from Section 3, we can visualize a definite integral using a plot with the `fill` option set to `True`.  For example, the integral $\int_1^3 x^2 \, dx$ can be represented graphically as the area above the x-axis, below the curve $y=x^2$, and between $x=1$ and $x=3$.  We can get Sage to draw this picture by creating a plot for the curve, a plot for the shaded area, and then combining and showing the combined plot.

When you execute the following code:

```python
f = x^2
curve = plot(f, (x, 0, 4), color='blue', thickness=2)
area  = plot(f, (x, 1, 3), fill=True, fillcolor='lightblue', fillalpha=0.6, color='blue')
show(curve + area)
```

The output is:

<p align="center">
  <img src="./Images/Section5Images/section5_DefiniteIntegralPlot1.png" alt="Graph of y = x^2 with the area under the curve shaded from x = 1 to x = 3" width="350">
</p>

### Shading the Area Between Two Curves.

Often you would like to draw an image of two curves with the area between the two curves shaded.  For example, suppose you had the curves $y = \frac{1}{4}x^2$ and $y = 2 \sqrt{x}$ and you wanted to shade the area between the two curves from $x=0$ to $x=4$.  You could do this by executing the following code:

```python
f = 1/4*x^2
g = 2*sqrt(x)

curves = plot(f, (x, 0, 6), color='blue') + plot(g, (x, 0, 6), color='red')    #plot for the two curves
area   = plot(f, (x, 0, 4), fill=g, fillcolor='lightgreen', fillalpha=0.6, color='blue')    # a plot for the shaded area between the two curves
show(curves + area)    # display the combined plots
```

Note in the code above where we defined `area`, the plot option `fill=g`.  This tells Sage to shade between the curve being plotted ($f$ in this case) and the curve defined by $g$.  Note that Sage will shade between the two curves regardless of which curve is on top or if the two curves cross.

### Plotting Surfaces and Volumes of Revolution

We can plot a surface of revolution by using the `revolution_plot3d` command.  There are 3 different ways to call this function.  In this section, we will focus on `revolution_plot3d(f, (tRange))` where $f$ is a function located in the x-z plane and $tRange = (t, t_{min}, t_{max})$, where $t$ is the independent variable.  The other variations are documented at SageMath [Surface of Revolution](https://doc.sagemath.org/html/en/reference/plot3d/sage/plot/plot3d/revolution_plot3d.html) documentation page.

To see how this command works, let's look at an example.  First, let's define our function $f$.  Here, we will use $u$ as the independent variable, define our function $f$, and then plot in 2-space.

```python
var('u')
f=1+u^2
plot(f, (u,0,2)).show(xmin=-1,xmax=3, ymin=-1,ymax=6)
```

<p align="center">
  <img src="./Images/Section5Images/section5_revolutionPlot3d_Plot1.png" alt="Graph of the curve 1 + u^2 for u from 0 to 2" width="350">
</p>


Now, let's use `revolution_plot3d` to plot about different axes.  In the above plot, it's important to note that the vertical axis is the z-axis, the horizontal axis is the x-axis, and y-axis points into the screen.

#### Example: Revolving Around the z-axis

```python
revolution_plot3d(f, (u,0,2))
```

By default, `revolution_plot3d` revolves around the z-axis.  The output below is what is produced and is what is expected, a paraboloid with vertex at (0, 0, 1).

<p align="center">
  <img src="./Images/Section5Images/section5_revolutionPlot3d_Plot2.png" alt="Paraboloid formed by revolving the curve around the z-axis" width="450">
</p>

The following command also draws the curve being revolved and sets the aspect ratio so that all axes have the same scaling.  

```python
revolution_plot3d(f, (u,0,2), show_curve=True, opacity=0.7).show(aspect_ratio=(1,1,1))
```

<p align="center">
  <img src="./Images/Section5Images/section5_revolutionPlot3d_Plot3.png" alt="Paraboloid shown with the revolved curve and equal scaling on all axes" width="450">
</p>

We can revolve around a different axis by using the `parallel_axis` option.

#### Revolve Around the x-axis:

```python
from sage.plot.plot3d.plot3d import axes
p =revolution_plot3d(f, (u,0,2), show_curve=True, opacity=0.7, parallel_axis = 'x', aspect_ratio=(3,1,1), axes=True)
a = axes(3,1.5, color='black')
show(p+a)
```

<p align="center">
  <img src="./Images/Section5Images/section5_revolutionPlot3d_Plot4.png" alt="Surface formed by revolving the curve parallel to the x-axis" width="450">
</p>

#### Revolve Around the y-axis:

```python
from sage.plot.plot3d.plot3d import axes
p =revolution_plot3d(f, (u,0,2), show_curve=True, opacity=0.7, parallel_axis = 'y', axes=True)
a = axes(3,1.5, color='black')
show(p+a)
```

<p align="center">
  <img src="./Images/Section5Images/section5_revolutionPlot3d_Plot5.png" alt="Surface formed by revolving the curve parallel to the y-axis" width="350">
</p>

#### Controlling the Angle of Revolution

In the plots above, the first parameter `(u,0,2)` controls the range of horizontal values that will be drawn on the curve that is to be rotated.  By default, the angle of rotation is $2\pi$.  You can specify the angle of rotation by adding `(angle start, angle end)` immediately after the `(u, 0, 2)` argument.

For example, the following will give you the half of the paraboloid where $x \leq 0$.

```python
revolution_plot3d(f, (u,0,2), (pi/2, 3*pi/2), show_curve=True)
```


In the following video, the use of `revolution_plot3d` is demonstrated. <br> <strong>Video: </strong>[revolution_plot3d](https://www.youtube.com/watch?v=HFuGxht7U40) 

And finally, just for fun, here's a little bit of code that draws a couple of donuts by revolving a circle about an axis.

```python
# Draw two donuts by rotating a circle about 2 different axes.
from sage.plot.plot3d.plot3d import axes
var('y')

# First convert circle to function form and display equations.
soln = solve( (x-2)^2 + (y-3)^2==1, y)
fBottom = soln[0].rhs()
fTop = soln[1].rhs()
show("fBottom = ", fBottom)
show("fTop = ", fTop)
print("")

# Draw first donut by revolving about x-axis
pTop =revolution_plot3d(fTop, (x,1,3), show_curve=True, opacity=0.7, parallel_axis = 'x')
pBottom =revolution_plot3d(fBottom, (x,1,3), show_curve=True, opacity=0.7, parallel_axis = 'x')
a = axes(4,1.5, color='black')
show("Revolve Around x-axis:")
show(pTop + pBottom + a)

# Draw second donut by revolving about z-axis.
# Add some different colors for fun.
show("Revolve Around z-axis:")
pTop = revolution_plot3d(fTop, (x,1,3), show_curve=True, opacity=0.7, parallel_axis = 'z', color='white')
pBottom =revolution_plot3d(fBottom, (x,1,3), show_curve=True, opacity=0.7, parallel_axis = 'z', color='red')
show(pTop + pBottom + a)
```

When you execute the above program, it will display the equations of the curve and then draw each donut -- the first revolved about the x-axis, the 2nd about the z-axis.  

| Revolved About x-axis | Revolved About z-axis |
| :---: | :---: |
| ![Donut shape formed by revolving a circle about the x-axis](./Images/Section5Images/section5_donutPlot1.png) | ![Donut shape formed by revolving a circle about the z-axis](./Images/Section5Images/section5_donutPlot2.png) |

<!-- NAV START -->

---

[← Previous: 3-D Plots](Section4.md) | [Contents](index.md) | [Next: Beyond Calculus II →](Section6.md)

<!-- NAV END -->
