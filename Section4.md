# Section 4:  3-D Plots in SageMath

This section will go over some of the more commonly used 3-D image generation in SageMath.  For a more complete and detailed look, go to the [3-D Graphics Page](https://doc.sagemath.org/html/en/reference/plot3d/) at SageMath.

## Plotting Functions

Producing a 3-D plot of a function in SageMath can be done by using the `plot3d` command.

### Example:
>> `var("x y")`  
>> `f(x, y) = x^2 - y^2`  
>> `plot3d( f(x,y), (x,-1,1), (y,-1,1))`  

