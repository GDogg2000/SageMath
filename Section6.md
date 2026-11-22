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

It's worth noting in the last example, the final computation is commented out.  This is because the series is divergent and if you try to execute that command it will cause a runtime error.







## Linear Algebra

???

## Differential Equations

???