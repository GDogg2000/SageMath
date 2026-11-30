# Section 6:  Course Specific Applications Beyond Calculus II

In this section we'll take a look a a few features of SageMath that might be useful in Calculus III and beyond.


### Vectors, Dot Products, and Cross Products.  Plotting Vectors and Planes.

In SageMath, you can create a vector with the `vector` command.  

#### Example: Defining Vectors, Addition, Subtraction, and Scalar Multiplication

In this example, we define two vectors and then performa addition, subtraction, and scalar multiplication using these vectors.

> `v=vector([1,3,-1])`
> `u=vector([2,sqrt(5)-3,1])`
>
> `show("v = ", v)`
> `show("u = ", u)`
> `show("v+u = ", u+v)`
> `show("v - u = ", u-v)`
> `show("sqrt(2)*v = ", sqrt(2)*v)`

**The ouput is:**
<p align="center">
  <img src="./Images/Section6Images/section6_vectorImage1.png" alt="plot of a definite integral" width="350">
</p>

#### Example: Dot Product and Cross Product

In SageMath, we can easily compute the dot poduct and cross product of two vectors.

> `v=vector([1,3,-1])`
> `u=vector([2,sqrt(5)-3,1])`
> 
> `show( LatexExpr(r"\vec {v} \cdot \vec {u} = "), > `v.dot_product(u))`
> `show( LatexExpr(r"\vec {v} \times \vec {u} = "), v.cross_product(u))`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_vectorImage2.png" alt="plot of a definite integral" width="350">
</p>

You can also multiply a a vector by a matrix with appropriate size.  In the example below, we create a $3 \times 3$ matrix and multiply it with vector $\vec {v}$. Note that even though SageMath displays vectors as row vectors, $\vec {v}$ is a $3 \times 1$ vector.

#### Example:  Matrix Times a Vector

> `v=vector([1,3,-1])`
> `M=matrix([  [1, 2, 1], [2, 0, -1] , [0,1, 1]  ])`
> `show( LatexExpr( r"{M} \vec {v} = "), M*v)`

Execute the above code and verify that you get the expected output.



#### Example:  Finding Vector Normal To the Plane and Drawing the Picture

In the following example, given a point and two vectors, we'll graph the plane through the point parallel to the given vectors.  We'll also compute the normal vector and include the given vectors and normal vector in our plot.

> `# Define the given point and vectors`
> `P = vector((-1,4,5))  # given point`
> `v = vector((1,-5,2) ) # given vector v`
> `w = vector((2, 3, 4) )# given vector w`
>
> `# create a plot of the given vectors and the point`
> `pPlot = plot( point(P, size = 150, color='red'))`
> `vPlot = plot(v, start = P, color = 'red', thickness=8)`
> `wPlot = plot(w, start=P, color='red', thickness=8)> `
> `givenVectorPlot = vPlot + wPlot + pPlot`
>
> `# create a plot for the line through point P parallel through v and a plot`
> `# for the line through w and parallel to w`
> `var('s, t') # parameters for the parametric plot`
> `vLinePlot = parametric_plot3d(P + v*s, (s,-3,3), color = 'lime', thickness = 2, opacity = .2)`
> `wLinePlot = parametric_plot3d(P + w*t, (t, -3,3), color = 'lime', thickness =2, opacity=.2)`
>
> `# plot the plane that is parallel to v and w passing through P using the parametric`
> `# equation of the plane.`
> `planePlot = parametric_plot3d(P + v*s + w*t, (s, -3,3), (t,-3,3), color = 'coral', opacity = .6)`
>
> `# find the normal vector to the plane.  Than create a plot for that vector so`
> `# it can be added to the picture.`
> `n = v.cross_product(w)`
> `nPlot = plot(.5*n, start = P, color = 'red', thickness=8) # normal vector is a little long, so scale by 1/2`
>
> `# combine all the plots and then display`
> `finalPlot = planePlot + vLinePlot + wLinePlot + nPlot + givenVectorPlot`
> `show(finalPlot)`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_planeAndNormalPlot.png" alt="plot of a definite integral" width="350">
</p>


<strong>Video: </strong>[Demonstration of this Example](https://www.youtube.com/watch?v=6MT-FghKbYc)

## Sequences and Series

In SageMath, you define a sequence by defining a function.  For example, in the code below we define a sequence with the function $a(n)$, store the first 10 elements of the sequence in an array named *terms*, and then display the 1st ten elements of the sequence by displaying the contents of the array using the `show` command.

### Defining a Sequence and Finding the Limit

> `a(n) = (-1)^n / n`
> `terms = [a(n) for n in (1..10)]` &emsp;   `# store the first 10 terms of sequence in array terms`
> `show( terms )` &emsp; `# display the contents of array terms`

We can find the limit of the sequence by executing the following command:

> `limit( a(n), n=oo)`

### Finite Sums and Plotting Sequences

To find the a finite sum in a sequene, we can use the `sum` command with a `for` clause.  For example, to find the sum of the first 10 terms in the sequence defined by $a(n)$, we can execute:

> `sum(a(n) for n in (1..10))` &emsp; `# output is -1627/2520`

Interestingly enough, if we wanted to graph our sequence, we can also use the `sum` command by using a Graphics object as an argument to the sum command.  In SageMath, Sage defines `+` on `Graphics` objects to comine them into one plot, so `sum(...)` is just repeated addition of plots.  We construct `point(n, a(n))` as the argument to our show command and loop through the elements we would like to plot.  Here's the code:

> `sequencePlot = sum( point( (n, a(n)) ) for n in (1..20))`
> `show(sequencePlot, title="The Sequence {a(n)}")`

**The output is:** 

<p align="center">
  <img src="./Images/Section6Images/section6_sequencePlot1.png" alt="plot of a definite integral" width="350">
</p>

### Finite and Infinite Series

We can compute the sum of both finite and infinite series using the `sum` command.  `sum`, like `integral` has the `hold=True` as an option.  The following example demonstrates computing both finite an infinte series and displaying the results.

> `show( sum( (1/2)^n,n,1,3, hold=True) == sum( (1/2)^n,n,1,3) )`
> `show( sum( (1/2)^n,n,1,oo, hold=True) == sum( (1/2)^n,n,1,oo) )`
> `show( sum( (-1)^(n+1)*(1/n),n,1,3, hold=True) == sum( (-1)^(n+1)*(1/n),n,1,3) )`
> `show( sum( (-1)^(n+1)*(1/n),n,1,oo, hold=True) == sum( (-1)^(n+1)*(1/n),n,1,oo) )`
> `show( sum( (1/n),n,1,3, hold=True) == sum( (1/n),n,1,3) )`
> `# divergent series -- show( sum( (1/n),n,1,oo, hold=True) == sum( (1/n),n,1,oo) )`

**The output is:** 

<p align="center">
  <img src="./Images/Section6Images/section6_seriesOutput1.png" alt="infinite series output" width="350">
</p>

Note that in the code above, the final computation is commented out.  This is because the series is divergent -- if you try to execute that command it will cause a runtime error.

### Taylor Series

To compute the Taylor series of a function, use either .talyor() or .series().  These two functions are very similar, but differ slightly.  Before we discuss the difference, let's look at a quick example.

When you execute the following:
>  `f=exp(x)`
>  `tp = f.taylor(x,0,5)` &emsp; `# .taylor(var, center, degree)`
>  `show(tp)`
>  `ts = f.series(x==0, 5)` &emsp; `# .series( var == center, degree)`
>  `show(ts)`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_taylorImage1.png" alt="infinite series output" width="350">
</p>

So, we can see from the code above that the arguments to the function .taylor() and .series() take on a slightly different form.  The outputs differ as well: .taylor() returns a symbolic polynomial whereas .series() returns a symbolic series object that includes the $O(x^n)$ term.  Not apparent from the output is that the result is computed with a different backend: .taylor() is computed with Maxima (a Python library), whereas .series() is computed using SageMath specialized libraries.  Thus, it might be possible that .taylor() could be computed in some instance where .series() cannot and vice-versa.  Finally, because .taylor() returns an ordinary expression, it's result may be used directly whereas .truncate() may need to be applied to the result of .series() in order to use the result.

### Taylor Series Examples

#### Example: Using .truncate() with .series()

> `f=exp(x)`
> `tp = f.series(x==0,6)`
> `show(tp)`  &emsp; `# show the taylor series`
> `show(tp.truncate())`  &emsp; `# show the truncated taylor series`
> `print()`
> `show("tp(x=1) will cause a runtime error.")`
> `show("tp.truncate()(x=1) will work.  The output is:  ", tp.truncate()(x=1))`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_taylorImage2.png" alt="infinite series output" width="350">
</p>


#### Example: Plotting Taylor Series

Here is an example where we graph $f(x)=sin(x)$ along with the odd Taylor Polynomials 3 through 9.

>  `f=3*sin(x)`
>  `fPlot=plot(f,(x,-2*pi,2*pi), color='black', thickness=3, legend_label = "f(x)=3*sin(x)", zorder=10)`
>  `maxDegree = 9`
>  `plotColors = rainbow(maxDegree+1)`
>
>  `for n in range(3, maxDegree + 1, 2):`
>  &emsp; `    ts=f.taylor(x,0,n)`
>  &emsp; `    label = "P" + str(n) +"(x)"`
>  &emsp; `    fPlot = fPlot + plot(ts,(x,-7,7), thickness=2, color=plotColors[n], legend_label = label)`
>
>  `fPlot.show(ymin=-8.5, ymax=8.5)`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_taylorImage3.png" alt="infinite series output" width="450">
</p>

### Partial Derivatives

In SageMath, when you use `diff()` or its synonyum `derivative()` and name the variable you want to differentiate with respect to, Sage treats all other variables as constants.  To experiment, try the following:

> `var('x y z')`
> `f = x^2*y^3 + sin(x*y) + z*x`  

** First Partials: **

> `diff(f, x)` &emsp; `# ∂f/∂x`
> `diff(f, y)` &emsp; `# ∂f/∂y`
> `f.diff(z)` &emsp; `# method form, same idea`

** Higher Order and Mixed Partials:**

> `diff(f, x, 2)` &emsp; `# ∂²f/∂x²`
> `diff(f, x, y)` &emsp; `# differentiate by x, then y`
> `diff(f, x, 2, y, 1)` &emsp; `# twice by x, then once by y`

** Evaluating at a Point **

To differentiate at a point, differentiate first, then evalute:

> `fx = diff(f, x)`
> `fx(x=1, y=pi, z=0)`

Note that if you define the function with arguments, the derivative stays as a callable function.

> `g(x, y) = x^2*y + y^3`
> `gx = diff(g, x)`  
> `show( "gx: ", gx )`  &emsp; ` # gx: (x, y) |--> 2*x*y`
> `show("gx(1,2) = ", gx(1,2))`  &emsp; `# gx(1,2) = 4`

** The Gradient, Hessian, and Jacobian **

There are methods to compute the gradient and hessian of a function.

> `f.gradient([x, y, z])`&emsp; `# vector of first partials`
> `f.hessian()`&emsp; `# matrix of second partials`

To compute the Jacobian of a vector valued function, use `jacobian(...)`.

> `var('v')`
> `v=[x^2*y, x + sin(y)]`
> `jacobian(v, [x, y])`


### Double Integrals

Similar to derivative, SageMath has no separate double integral command.  Instead, you nest `integral()` calls, applying the inner integral first.

Suppose we wanted to compute $\int_0^2 \int_1^3 xy^2 \, dy \, dx$.

We could type:
> `var('x y')`
> `f = x*y^2`
> `inner = integral(f, y, 1, 3)`  &emsp; `# integrate over y first: 26/3*x`
> `integral(inner, x, 0, 2)` &emsp; `# 52/3`

Or, we could replace the last two lines with the single line:

> `integral(integral(f, y, 1, 3), x, 0, 2)`

Sometimes the limits of integraion can depend on the outer variable.  For example, if we were to integrate $f$ over the triangle $0 \leq y \leq x, 0 \leq x \leq 1$, we would want to compute $\int_0^1 \int_0^x  xy^2 \,  \, dy dx$  .  

We could compute this integral by typing:  

`integral(integral(f, y, 0, x), x, 0, 1)` &emsp;    `# 1/15`

Note that the `hold=True` option works with double integrals as well.  Just be sure to hold the result of each integral.  

For example, try executing:

> `show( integral(integral(f, y, 0, x, hold = True), x, 0, 1, hold = True) == integral(integral(f, y, 0, x, hold = True), x, 0, 1)  ) `

## Differential Equations

### Slope Fields and Vector Fields

A common way to visualize solutions to a 1st order differential equation is to draw a slope field.  For example, suppose we wanted to visualize the solutions to the differential equation $\frac{dy}{dx}=f(x,y)$ where $f(x,y)=y(1-y)$. We can use SageMath to plot the slope field using the following commands:

> `var('x y')`
> `plot_slope_field(y*(1 - y), (x, 0, 5), (y, -1, 2))`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_slopeFieldImage1.png" alt="infinite series output" width="450">
</p>

We can add arrows to show the direction of motion by adding some options as follows:

> `plot_slope_field(y*(1 - y), (x, 0, 5), (y, -1, 2), headaxislength=3, headlength=3)`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_slopeFieldImage2.png" alt="infinite series output" width="450">
</p>

We can draw a vector field for a vector valued function using the `plot_vector_field` command.  For example, to plot the vector field for the function $\vec{f}(x,y) = \begin{bmatrix} \sin x \\ \cos y \end{bmatrix}$. 

We could type: 

> `var('x y')`
> `plot_vector_field((sin(x), cos(y)), (x, -3, 3), (y, -2, 2), plot_points = 15)`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_vectorFieldPlot1.png" alt="infinite series output" width="450">
</p>

The direction of each vector is the same as the function value and the length of each vector is a rough representation of the magnitude of that vector.  The option `plot_points = 15` says to plot 15 vectors horizontally and 15 vectors vertically (a total of 225 vectors).   

### Solving Differential Equations Using `desolve(...)`

You can solve a a 1st or 2nd order ODE, including IVP and BVP using `desolve(...)`.  The command is as follows:
> `desolve(`
> &emsp; `de,`
> &emsp; `dvar,`
> &emsp; `ics=None,`
> &emsp; `ivar=None,`
> &emsp; `show_method=False,`
> &emsp; `contrib_ode=False,`
> &emsp; `algorithm='maxima'`
> `)`

To use, you'll need to declare the unknown as a function first:

> `t=var('t')`
> `y=function('y')(t)`

Then, you can solve 1st and 2nd order ODE's as follows:

> `# first order: y' + 2y = e^t`
> `show( desolve(diff(y, t) + 2*y == exp(t), y, ivar=t) )`
>
> `# with initial condition y(0) = 1`
> `show( desolve(diff(y, t) + 2*y == exp(t), y, ics=[0, 1], ivar=t) )`
>
> `# second order IVP: y(0) = 1, y'(0) = 0`
> `show( desolve(diff(y, t, 2) + 3*diff(y, t) + 2*y == 0, y, ics=[0, 1, 0], ivar=t) )`


## Linear Algebra

???

