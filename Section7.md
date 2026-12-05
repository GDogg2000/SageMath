# Section 7:  Interactive Cells

A SageMath interactive cell is a SageMath function that turns parameters into widgets (e.g. sliders, checkboxes, textboxes, etc) allowing the author to easily share interactive modules with others either in a Jupyter Notebook or embedded into webpages.  In this section, we will talk about how to create interactive cells.  Before we do that, we must first go over a little bit of programming.  For a more in depth discussion of programming, see the [SageMath Programming Tutorial](https://doc.sagemath.org/html/en/prep/programming.html).

We can write a small little program that defines a function named `myplot` that takes a single argument, the rule of a function, and then displays the graph of that function on the interval from $x \in [-3,3]$.  In this example, the default argument value is x^2, allowing this function to be called with no argument as well.

```python
def myplot(f=x^2):
    show(plot(f,(x,-3,3)))
```

Once the above code is executed, you can call your function `myplot` as follows:

```python
myplot()    #call with default arguement f=x^2
myplot(x^3) #call function setting parameter f=x^3
```

To change this into an interactive cell, simply preface the function with `@interact`.

#### Example: An Interactive Cell
```python
@interact
def myplot(f=x^2):
    show(plot(f,(x,-3,3)))
```
When the above code is executed, the output is now a cell containing an editable texbox containing the value x^2 and with label $f$, and the graph of $f(x)=x^2$.  The value "x^2" can be changed to any valid expression and the graph will automatically update in the cell.

Note that the we have still defined a function named `myplot` that we can call on its own, separate from the interactive cell.  In many cases, we are simply trying to create an interactive cell and not define a stand-alone function.  In such cases, we can name the function "_", which is convention for defining a function with a "throw-away" name.

Let's add some complexity to our function by adding an some parameters for the lower and upper bound of the x-interval over which we are graphing.

```python
@interact
def _(f=('$f(x)=$', x^2), a=('x-min:', -3), b=('xmax:', 3)):
    show(plot(f,(x,a,b)))
```

**The output is:**
<p align="center">
  <img src="./Images/Section7Images/section7 _interactImage1.png" alt="A screenshot of the @interact cell" width="450">
</p>

Note that each parameter to the function becomes a control that the user can interact with in the interactive cell.  For each control, we can pass the pair `('label', default_value)`.  There are many different types of controls that are available, and depending upon the type of the value, a there is a default control type if one is not specified.  In our example, the rule of the function has a text-box control and the values $a$ and $b$ have a slider control.

We can specify the type of control we want for each parameter.  In the following code, we specifiy an input_box for $f$, and specify the width of the text box.  Then, instead of parameters $a$ and $b$, we have instead have a `range_slider` whose key arguments are `vmin, vmax, step_size, default, label, display_value`.  Note that many of these arguments has a default value, so if none is set, default values will be assigned.  So, for example, since we did not define the `step_size` in our `range_slider`, the default value of 1 will be assigned.  In addition to these changes, we have added some controls for shading, the color of the plot, and whether or not the axes should be shown. 

```python
@interact
def _(f=input_box(x^2,width=20),
color=color_selector(widget='colorpicker', label=""),
axes=True,
fill=True,
zoom=range_slider(-5,5,default=(-3,3))):
    show(plot(f,(x,zoom[0], zoom[1]), color=color, axes=axes,fill=fill))
```

**The output is:**
<p align="center">
  <img src="./Images/Section7Images/section7 _interactImage2.png" alt="A screenshot of the @interact cell" width="450">
</p>



## Programming Your Own Function in SageMath

[Sage Quickstart On Interactive Plots](https://doc.sagemath.org/html/en/prep/quickstarts/interact.html)