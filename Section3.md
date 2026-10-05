# Section 3:  Graphing in Sage

The following example demonstrates combining plots, labeling the axes, adding a legend, and using color and thickness.

>## Example:
>>  1. `p1 = plot(sin(pi*x), -pi, pi, legend_label='f(x) = sin($\\pi$x)', color='red')'  
>>  2. `p1.axes_labels(['x', 'y'])  # add axes labels`   
>>  3. `p2 = plot(cos(pi*x),-pi,pi, legend_label='g(x)=cos($\\pi$x)', color='green', thickness = 1.5)`
>>  4. `finalPlot = p1 + p2`
>>  5. `finalPlot.show(legend_loc='upper left')`   

The graph produced by executing the code above is:  
<p align="center">
  <img src="./Images/section3_comginedSineAndCosineCurve.png" alt="Multiple graphs on single axes" width="350">
</p>

