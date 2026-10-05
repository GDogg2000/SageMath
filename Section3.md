# Section 3:  Graphing in Sage

The following example demonstrates combining plots, labeling the axes, adding a legend, and using color and thickness.

>### Example:
>>  1. `p1 = plot(sin(pi*x), -pi, pi, legend_label='f(x) = sin($\\pi$x)', color='red')'  
>>  2. `p1.axes_labels(['x', 'y'])  # add axes labels`   
>>  3. `p2 = plot(cos(pi*x),-pi,pi, legend_label='g(x)=cos($\\pi$x)', color='green', thickness = 1.5)`
>>  4. `finalPlot = p1 + p2`
>>  5. `finalPlot.show(legend_loc='upper left')`   

The graph produced by executing the code above is:  
<p align="center">
  <img src="./Images/section3_comginedSineAndCosineCurve.png" alt="Multiple graphs on single axes" width="350">
</p>

## Gridlines and Graph Frames

The way your axes look and are labelled are controlled primarily via the `gridlines` and `frame` option. For gridlines, the basic options are "major", "minor", or "False".  For the frame option, the choices are "True" or "False".  For both of these options, there is a default option, so one may omit specifying an option if the default look is sufficient.  So that we can get a feel for the different options, here are the 6 possibilities that are obtainable by choosing the different possibilities for these options:

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = "major", frame = False, legend_label = 'Plot 1')`  

<p align="center">
  <img src="./Images/section3_plot1.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = 'minor', frame = True, legend_label = 'Plot 2')`  

<p align="center">
  <img src="./Images/section3_plot2.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = True, frame = True, legend_label = 'Plot 3')`  

<p align="center">
  <img src="./Images/section3_plot3.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = 'minor', frame = False, legend_label = 'Plot 4')`  

<p align="center">
  <img src="./Images/section3_plot4.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = False, frame = False, legend_label = 'Plot 5')`  

<p align="center">
  <img src="./Images/section3_plot5.png" alt="grindlines = major, frame = false" width="350">
</p>

>> `plot(x^3 - x, -2, 2, thickness = 2, gridlines = False, frame =True, legend_label = 'Plot 6')`  

<p align="center">
  <img src="./Images/section3_plot6.png" alt="grindlines = major, frame = false" width="350">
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

If you notice in the previous examples, the tickmark labeling did not coincide with the placement of the gridlines.  You can control wich tickmarks are labeled via the `ticks` option.





