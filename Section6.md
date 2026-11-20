# Section 6:  Course Specific Applications -- Calculus III and Beyond

In this section we'll take a look at applications that might be relevant to Calculus III and beyond.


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


You can compute a dot product with ...
You can compute a cross product with ...
In the following example, we'll vectors v and w along with the plane that is parallel to those two vectors.  Additionally, we'll compute the vector perpendicular to v and w and add it to the plot.

<strong>Video: </strong>[Demonstration of this Example](https://www.youtube.com/watch?v=6MT-FghKbYc)


## Linear Algebra

???

## Differential Equations

???