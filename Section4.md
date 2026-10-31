# Section 4:  3-D Plots in SageMath

This section will go over some of the more commonly used 3-D image generation in SageMath.  For a more complete and detailed look, go to the [3-D Graphics Page](https://doc.sagemath.org/html/en/reference/plot3d/) at SageMath.

## Plotting Functions

Producing a 3-D plot of a function in SageMath can be done by using the `plot3d` command.

> ### Example:
>> `var("x y")`  
>> `f(x, y) = x^2 - y^2`  
>> `plot3d( f(x,y), (x,-1,1), (y,-1,1))`  

And just like with the `plot` command, there are several options that can be applied to change the look of the picture.

### Examples:
> ### Example:  Change Color and Add a Mesh
>> `plot3d( f(x,y), (x,-1,1), (y,-1,1), mesh=True, color = 'orange' )`  

> ### Example:  Multiple Plots, Opacity
>> `f(x,y)=x^2-y^2`  
>> `g(x,y)=2`  
>> `xmin, xmax, ymin, ymax = -2, 2, -2, 2`  
>> `p1 = plot3d(f(x,y), (x,xmin, xmax), (y,ymin, ymax), color='yellow', mesh=True)`  
>> `p2 = plot3d(g(x,y), (x,xmin, xmax), (y,ymin, ymax), color='green', opacity=.6)`  
>> `show(p1 + p2)`  

> ### Example:  Applying a Colormap
>> `var('x y')`  
>> `f(x,y)=x^2 - y^2`  
>> `cm = colormaps.hsv  # Choose a colormap like hsv, jet, viridis, etc.`  
>> `def c(x, y):`  
>> &emsp; `    return float( abs(f(x,y))) % 1` <span style = "color:green"># Must return a value between 0 and 1`  </span>
>> 
>> `P = plot3d(x^2 - y^2, (x, -1, 1), (y, -1, 1), color=(c, cm), colorbar=true)`  
>> `P.show()` 

### Frame and Axes

By default, for a 3D plot, the image is framed and the axes are not drawn.  You can control this via the frame and axes options.

> ### Example: Frame and Axes
>> `plot3d( f(x,y), (x, xmin, xmax), (y, ymin, ymax), frame=False, axes=True)`  

You can draw axes with arrows and control the color via the `axes(length, radius)` where `length` is the length of the axes in each direction and `radius` is the radius of the arrow.  In order to use `axes`, you must import the `axes` function.

> ### Example: Using `axes(...,...)`
>> `from sage.plot.plot3d.plot3d import axes`  
>> `p1 = plot3d( f(x,y), (x, -2, 1.5), (y, -2, 2), color='purple', opacity=.7)`   
>> `a = axes(4,1.5, color='black')`   
>> `show(p1 + a, aspect_ratio=[1,1,.5])`   