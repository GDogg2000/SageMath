# Section 6:  Course Specific Applications Beyond Calculus II

In this section we'll take a look a few features of SageMath that might be useful in Calculus III and beyond.


### Vectors, Dot Products, and Cross Products.  Plotting Vectors and Planes.

In SageMath, you can create a vector with the `vector` command.  

#### Example: Defining Vectors, Addition, Subtraction, and Scalar Multiplication

In this example, we define two vectors and then perform addition, subtraction, and scalar multiplication using these vectors.

> `v=vector([1,3,-1])`
> `u=vector([2,sqrt(5)-3,1])`
>
> `show("v = ", v)`
> `show("u = ", u)`
> `show("v+u = ", u+v)`
> `show("v - u = ", u-v)`
> `show("sqrt(2)*v = ", sqrt(2)*v)`

**The output is:**
<p align="center">
  <img src="./Images/Section6Images/section6_vectorImage1.png" alt="plot of a definite integral" width="350">
</p>

#### Example: Dot Product and Cross Product

In SageMath, we can easily compute the dot product and cross product of two vectors.

> `v=vector([1,3,-1])`
> `u=vector([2,sqrt(5)-3,1])`
> 
> `show( LatexExpr(r"\vec {v} \cdot \vec {u} = "), v.dot_product(u))`
> `show( LatexExpr(r"\vec {v} \times \vec {u} = "), v.cross_product(u))`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_vectorImage2.png" alt="plot of a definite integral" width="350">
</p>

You can also multiply a vector by a matrix with appropriate size.  In the example below, we create a $3 \times 3$ matrix and multiply it with vector $\vec {v}$. Note that even though SageMath displays vectors as row vectors, $\vec {v}$ is a $3 \times 1$ vector.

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
> `wPlot = plot(w, start=P, color='red', thickness=8)`
> `givenVectorPlot = vPlot + wPlot + pPlot`
>
> `# create plots of the line through point P parallel through v and a plot`
> `# for the line through w and parallel to w`
> `var('s, t') # parameters for the parametric plot`
> `vLinePlot = parametric_plot3d(P + v*s, (s,-3,3), color = 'lime', thickness = 2, opacity = .2)`
> `wLinePlot = parametric_plot3d(P + w*t, (t, -3,3), color = 'lime', thickness =2, opacity=.2)`
>
> `# plot the plane that is parallel to v and w passing through P using the parametric`
> `# equation of the plane.`
> `planePlot = parametric_plot3d(P + v*s + w*t, (s, -3,3), (t,-3,3), color = 'coral', opacity = .6)`
>
> `# find the normal vector to the plane.  Then create a plot for that vector so`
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

In SageMath, you define a sequence by defining a function.  For example, in the code below we define a sequence with the function $a(n)$, store the first 10 elements of the sequence in an array named *terms*, and then display the first ten elements of the sequence by displaying the contents of the array using the `show` command.

### Defining a Sequence and Finding the Limit

> `a(n) = (-1)^n / n`
> `terms = [a(n) for n in (1..10)]` &emsp;   `# store the first 10 terms of sequence in array terms`
> `show( terms )` &emsp; `# display the contents of array terms`

We can find the limit of the sequence by executing the following command:

> `limit( a(n), n=oo)`

### Finite Sums and Plotting Sequences

To find the finite sum of a sequene, we can use the `sum` command with a `for` clause.  For example, to find the sum of the first 10 terms in the sequence defined by $a(n)$, we can execute:

> `sum(a(n) for n in (1..10))` &emsp; `# output is -1627/2520`

Interestingly enough, if we wanted to graph our sequence, we can also use the `sum` command by using a Graphics object as an argument to the sum command.  In SageMath, Sage defines `+` on `Graphics` objects to combine them into one plot, so `sum(...)` is just repeated addition of plots.  We construct `point(n, a(n))` as the argument to our show command and loop through the elements we would like to plot.  Here's the code:

> `sequencePlot = sum( point( (n, a(n)) ) for n in (1..20))`
> `show(sequencePlot, title="The Sequence {a(n)}")`

**The output is:** 

<p align="center">
  <img src="./Images/Section6Images/section6_sequencePlot1.png" alt="plot of a definite integral" width="350">
</p>

### Finite and Infinite Series

We can compute the sum of both finite and infinite series using the `sum` command.  `sum`, like `integral` has the `hold=True` as an option.  In the following example we compute both finite and infinte series and display the results.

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

To compute the Taylor series of a function, use either .taylor() or .series().  These two functions are very similar, but differ slightly.  Before we discuss the difference, let's look at a quick example.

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

So, we can see from the code above that the arguments to the function .taylor() and .series() take on a slightly different form.  The outputs differ as well: .taylor() returns a symbolic polynomial whereas .series() returns a symbolic series object that includes the $O(x^n)$ term.  Not apparent from the output is that the result is computed with a different backend: .taylor() is computed with Maxima (a computer algebra system written in Lisp that SageMath calls), whereas .series() is computed using SageMath specialized libraries.  Thus, it might be possible that .taylor() could be computed in some instance where .series() cannot and vice-versa.  Finally, because .taylor() returns an ordinary expression, its result may be used directly whereas .truncate() may need to be applied to the result of .series() in order to use the result.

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

## Partial Derivatives

In SageMath, when you use `diff()` or its synonym `derivative()` and name the variable you want to differentiate with respect to, Sage treats all other variables as constants.  To experiment, try the following:

> `var('x y z')`
> `f = x^2*y^3 + sin(x*y) + z*x`  

**First Partials:**

> `diff(f, x)` &emsp; `# ∂f/∂x`
> `diff(f, y)` &emsp; `# ∂f/∂y`
> `f.diff(z)` &emsp; `# method form, same idea`

**Higher Order and Mixed Partials:**

> `diff(f, x, 2)` &emsp; `# ∂²f/∂x²`
> `diff(f, x, y)` &emsp; `# differentiate by x, then y`
> `diff(f, x, 2, y, 1)` &emsp; `# twice by x, then once by y`

**Evaluating at a Point**

To differentiate at a point, differentiate first, then evaluate:

> `fx = diff(f, x)`
> `fx(x=1, y=pi, z=0)`

Note that if you define the function with arguments, the derivative stays as a callable function.

> `g(x, y) = x^2*y + y^3`
> `gx = diff(g, x)`  
> `show( "gx: ", gx )`  &emsp; ` # gx: (x, y) |--> 2*x*y`
> `show("gx(1,2) = ", gx(1,2))`  &emsp; `# gx(1,2) = 4`

**The Gradient, Hessian, and Jacobian**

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

Sometimes the limits of integration can depend on the outer variable.  For example, if we were to integrate $f$ over the triangle $0 \leq y \leq x, 0 \leq x \leq 1$, we would want to compute $\int_0^1 \int_0^x  xy^2 \,  \, dy dx$  .  

We could compute this integral by typing:  

> `integral(integral(f, y, 0, x), x, 0, 1)` &emsp;    `# 1/15`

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

We can draw a vector field for a vector valued function using the `plot_vector_field` command.  For example, to plot the vector field for the function $\vec{f}(x,y) = \begin{bmatrix} \sin x \\ \cos y \end{bmatrix}$, we could type:  

> `var('x y')`
> `plot_vector_field((sin(x), cos(y)), (x, -3, 3), (y, -2, 2), plot_points = 15)`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_vectorFieldPlot1.png" alt="infinite series output" width="450">
</p>

The direction of each vector is the same as the function value and the length of each vector is a rough representation of the magnitude of that vector.  The option `plot_points = 15` says to plot 15 vectors horizontally and 15 vectors vertically (a total of 225 vectors).   

### Solving Differential Equations Using `desolve(...)`

You can solve a 1st or 2nd order ODE, including IVP and BVP using `desolve(...)`.  The command is as follows:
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

Then, you can solve 1st and 2nd order ODEs as follows:

> `# first order: y' + 2y = e^t`
> `show( desolve(diff(y, t) + 2*y == exp(t), y, ivar=t) )`
>
> `# with initial condition y(0) = 1`
> `show( desolve(diff(y, t) + 2*y == exp(t), y, ics=[0, 1], ivar=t) )`
>
> `# second order IVP: y(0) = 1, y'(0) = 0`
> `show( desolve(diff(y, t, 2) + 3*diff(y, t) + 2*y == 0, y, ics=[0, 1, 0], ivar=t) )`

### Plotting Solutions Along With the Slope-Field

`desolve` returns an expression that is the solution to a differential equation.  We can plot this expression or assign it to a function to evaluate the solution at different values.

**Example:  Plotting a Solution to An IVP**  

> `t = var('t'); y = function('y')(t)` &emsp;  `# declare variable t and function variable y(t)`
>
> `y(t) = desolve(diff(y, t) + 2*y == exp(t), y, ics=[0, 1], ivar=t)`
> `plot(y(t), (t, 0, 3), thickness=3).show(xmin=0,xmax=3,ymin=-2, ymax=7)`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_deSolnPlot1.png" alt="infinite series output" width="450">
</p>


**Example:  Plotting a Solution Along with a Slope-Field**  

> `t, Y = var('t, Y'); y = function('y')(t)` &emsp; `# declare variable t and function variable y(t)`
>
> `y(t) = desolve(diff(y, t) + 2*y == exp(t), y, ics=[0, 1], ivar=t)`
> `s1 = plot(y(t), (t, 0, 4), thickness=3)`
> `slopeFieldPlot = plot_slope_field( exp(t) - 2*Y, (t,0,3), (Y,-2,7))`
> `show(slopeFieldPlot + s1,xmin=0, xmax=3,ymin=-2, ymax=7 )`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_deSolnPlot2.png" alt="infinite series output" width="450">
</p>


**Example:  Plotting Several Solutions Along with a Slope-Field**  
> `t, Y = var('t, Y'); y = function('y')(t)` &emsp;  `# declare variable t and function variable y(t)`
> `yMin = -3; yMax = 8`
> `plotColors = rainbow(yMax - yMin)`
>
> `thePlot = plot_slope_field( exp(t) - 2*Y, (t,0,3), (Y,yMin,yMax)) # start with a slope-field plot`
>
> `#use a loop to vary the initial condition and build the plot`
> `for initialValue in range(yMin, yMax, 2):`
> &emsp;`    sol = desolve(diff(y, t) + 2*y == exp(t), y, ics=[0, initialValue], ivar=t)`
> &emsp;`    thePlot += plot(sol, (t, 0, 4), thickness=3, color=plotColors[initialValue - yMin])`
>
> `show(thePlot, xmin=0, xmax = 3, ymin=yMin, ymax=yMax )`

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_deSolnPlot3.png" alt="infinite series output" width="450">
</p>

### Laplace Transform

In SageMath, the command `laplace(expr, t, s)` will transform *expr* from a function of $t$ to a function of $s$.  Let's use the Laplace Transform and the facilities of SageMath to solve the IVP $y'(t) + 2y = e^{t}, y(0)=1$.

#### Example: Solving an ODE Using the Laplace Transform

> `t, s, Y = var('t s Y')`
> `y = function('y')(t)`
>
> `ode = diff(y, t) + 2*y == exp(t)`
>
> `# Step 1: transform both sides`
> `left = laplace(ode.lhs(), t, s)`
> `right = laplace(ode.rhs(), t, s)`
> `show(left == right)`
>
> `# Step 2: put in y(0) = 1 and call the unknown transform Y`
> `eqn = (left == right)`
> `eqn = eqn.subs({laplace(y, t, s): Y})` &emsp; `# name the unknown transform Y`
> `eqn = eqn.subs( {y.subs(t=0): 1} )`  &emsp; `# sub in initial condition y(0) = 1`
> `show(eqn)` &emsp; `# s*Y + 2*Y - 1 == 1/(s - 1)`
>
> `# Step 3: solve for Y(s)`
> `Ys = solve(eqn, Y)[0].rhs()`
> `show(Ys)`
>
> `# Step 4: Show the partial fractions`
> `show(Ys.partial_fraction(s))`
>
> `# Step 5: invert`
> `sol = inverse_laplace(Ys, s, t)`
> `show(sol)  # e^t/3 + (2/3)e^(-2t)`

Note that SageMath does have the command `desolve_laplace`, however that command can fail when Maxima needs additional assumptions.  Indeed, in this case, if you try to execute:

> `t = var('t'); y = function('y')(t)`
> `desolve_laplace(diff(y, t) + 2*y == exp(t), y, ics=[0, 1], ivar=t)`

an error will occur.

## Linear Algebra

### Creating Objects.  Basic Tools.

SageMath has built-in object types for both matrices and vectors.  We can create a $3\times2$ matrix $A$, a $2\times3$ matrix $B$, and a $3\times1$ vector v in SageMath print the matrices as follows:

> `A=matrix(QQ, [ [1,3], [-1,4],[2,2] ] )`
> `B=matrix(QQ, [ [1,0,4], [-1, -1, 2], [2, -2, 6]     ] )`
> `v=vector(QQ, [3,-2,1])`  
> `show("A = ", A)`
> `show("B = ", B)`
> `show("v = ", v)`

By default, vectors will be shown as row vectors.  If you would prefer to see the vector as a column vector, you can change the last line above to:

> `show("v = ", v.column() )`

The "QQ" indicates that our base ring choice is rationals (matrix entries will always be rational numbers).  Other choices are ZZ (integers), RR (real numbers, 53-bit precision), SR (Symbolic Ring -- allows entries like sqrt(2)), AA (Real Algebraic Numbers -- allows exact work with real roots like $\sqrt{2}$) among others.  See SageMath documentation for a complete list.  The base ring may be ommitted, and in that case Sage will choose automatically based upon the contents of the array.  To check what the base ring is, you can type something like `A.base_ring()`, and if you want to change the base ring, you can type something like `A.change_ring(ZZ)`.

The following examples show some of the more common features you'll use when working with vectors and matrices.

> `I3 = identity_matrix(QQ, 3)` &emsp; `# create a 3X3 identity matrix`
> `O3X2 = zero_matrix(QQ, 3,2)` &emsp; `# create a 3X2 zero matrix`
> `show(B*v)` &emsp; `multiply matrix and vector and show result`
> `show(B*A)` &emsp; `# multiply matrix with matrix and show result`
> `Bv = B.augment(v, subdivide=True)` &emsp; `# augment B with v.  subdivide=True draws a dividing line`
> `Bv.rref()` &emsp; `# outpus rref of Bv.  Bv remains unchanged.`
> `B.solve_right(v)` &emsp; `# solve Bx = v`

Note that with the `solve_right()` method, if there are infinitely many solutions, only one will be returned.  If there are no solutions, an error will be raised.

### Row Operations

Row operations will **change the matrix** to which they're applied, so if you want to keep the original matrix intact, make and work on a copy.

**Important:** Remember in SageMath, counting always starts at zero.  So, what a mathematician would typically call the 1st row is the 0th row in Sage.

#### Example: Elementary Row Operations

In the following example, we will make a copy of matrix B and then use row operations to transform the matrix into rref() form, showing the results along the way.

> `M = copy(B)`
> `show(M)`
>
> `M.add_multiple_of_row(1, 0, 1)` &emsp; `# 1*R0 + R1 -> R1`
> `M.add_multiple_of_row(2,0,-2)` &emsp;  `# -2*R0 + R2 -> R2`
> `show(M)`
>
> `M.rescale_row(1,-1)` # -1*R1 -> R1
> `M.add_multiple_of_row(2, 1, 2)` &emsp;  `# 2*R1 + R2 -> R2`
> `show(M)`
> `M.rescale_row(2, -1/14)` &emsp;  `# -1/14*R3 -> R3`
> `show(M)`
> `M.add_multiple_of_row(0,2,-4)` &emsp;   `# -4*R2 + R0 -> R0`
> `M.add_multiple_of_row(1, 2, 6)` &emsp;  `# 6*R2 + R1 -> R1`
> `show(M)`

### Matrix Algebra and Matrix Operations

The following examples demonstrate many of the various operations that can be performed with matrices.

#### Example: Matrix Algebra and Matrix Operations

> `A = matrix(QQ, [ [1,3], [-1,4],[2,2] ] )`
> `B = matrix(QQ, [ [1,0,4], [-1, -1, 2], [2, -2, 6]  ] )`
> `C = matrix(QQ, [ [2,1,1], [4,-3,1], [1,-1,2]] )`
> `v = vector(QQ, [3,-1])`
> 
> `show( "A = " + latex(A) + ", B = " + latex(B) + ", C = " + latex(C) + LatexExpr(r", \vec{v} = ") + latex(v.column()) )`
> `show( "B + C = " + latex(B + C) )` &emsp;  `# B+C`
> `show("A" + LatexExpr(r"\vec{v} = ") + latex( (A*v).column() ) )` &emsp;  `# A*v`
> `show("BC = " + latex(B*C))` &emsp;  `# B*C`
> `show("4B = " + latex(4*B))` &emsp;  `# scalar multiplication`
> `show( LatexExpr("B^{-1} = ") + latex(B.inverse()))` &emsp;  `# inverse of a matrix`
> `show( LatexExpr("A^{T} = "+ latex(A.transpose())))` &emsp;  `# transpose of a matrix`
> `show( "det(C) = " + latex( C.det() ))` &emsp;  `# determinant of a matrix`  

**The output is:** 
<p align="center">
  <img src="./Images/Section6Images/section6_matrixOperations1.png" alt="SageMath output of above code execution." width="450">
</p>



