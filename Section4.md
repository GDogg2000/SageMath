# Section 4:  3-D Plots in SageMath

This section will go over some of the more commonly used 3-D image generation in SageMath.  For a more complete and detailed look, go to the [3-D Graphics Page](https://doc.sagemath.org/html/en/reference/plot3d/) at SageMath.

## Plotting Functions with `plot3d`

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

## Plotting using `implicit_plot3d`

You've probably wondered how you are able to control the range of values on the z-axis.  Unfortunately when using `plot3d`, there is no easy way to do this.  If you want to control the range of values shown on the z-axis, one way to do this is to use the `implicit_plot3d` command instead.

To compare `plot3d` with 'implicit_plot3d`, let's start by graphing the function $f(x,y) =\frac{1}{x^2+y^2}$.

If you try executing the following code, you will get a very horrible looking picture.

>> `var('x, y')`  
>> `f(x,y)=1/(x^2+y^2)`  
>> `plot3d(f(x,y), (x,-2,2), (y,-2,2))`  

The reason for this is that as x and y go to zero, the values of z go to infinity.  SageMath automatically chooses the z-axis to try to fit all the data points and as a result, the max value on the z-axis is quite large thereby making the graph unreadaable.  We can fix this using the `implicit_plot3d` command.  

In the example below, we've restriced the z-axis to the interval [-1, 4].  Note that we need to introduce the variable z so that SageMath can recognize it.

> ### Example:  Using `implicit_plot3d` 
>> `var('x, y, z')`  
>> `implicit_plot3d( z==1/(x^2+y^2), (x,-2,2), (y,-2,2), (z,-1,4))`   

## 3D Parametric Plots

You can make a 3D parametric plots of curves and surfaces using the command `parametric_plot3d`.  To plot a surface, use `parametric_plot3d([f_x, f_y, f_z], (u, u_min, u_max))` and to plot a surface use `parametric_plot3d([f_x, f_y, f_z], (u_min, u_max), (v_min, v_max))`.

### Examples:

> ### Example:  A Curve Using `parametric_plot3d`
>> `var('u')`  
>> `parametric_plot3d( (sin(u), cos(u), u/10), (u,0, 10*pi), plot_points=250)`  

Note that the default number of points to be plotted for a curve is 75, so we used `plot_points=250` to smooth out the curve.

> ### Example: A Surface Using `parametric_plot3d`
>> `var('u,v')`
>> `parametric_plot3d((cos(u), sin(v), cos(v)+sin(u)), (u,0,2*pi), (v,-pi,pi)) `

> ### Example:  Add Some Color
> <strong>For fun, let's add a colormap. </strong>
>> `u, v = var('u,v')`  
>>  <span style="color:green"># define color function.  Must return a value between 0 and 1. </span>   
>> `def cf(u,v): return sin(u+v)^2`
>>  
>> <span style="color:green"># plot surface using our color function </span>   
>> `parametric_plot3d((cos(u), sin(v), cos(v)+sin(u)), (u,0,2*pi), (v,-pi,pi), color=(cf, colormaps.winter), plot_points=[150,150])`

In the above example, we used `plot_points=[150,150]` to smooth the surface.  For `parametric_plot3d`, the default value is `plot_points=[40,40]`.

