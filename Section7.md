# Section 7:  Interactive Cells

A SageMath interactive cell is a SageMath function that turns parameters into widgets (e.g., sliders, checkboxes, and text boxes), allowing the author to easily share interactive modules with others either in a Jupyter Notebook or embedded into webpages.  In this section, we will talk about how to create interactive cells.  Before we do that, we must first go over a little bit of programming.  For a more in-depth discussion of programming, see the [SageMath Programming Tutorial](https://doc.sagemath.org/html/en/prep/programming.html).

We can write a small program that defines a function named `myplot` that takes a single argument, the rule of a function, and then displays the graph of that function on the interval $x \in [-3,3]$.  In this example, the default argument value is `x^2`, allowing this function to be called with no argument as well.

```python
def myplot(f=x^2):
    show(plot(f,(x,-3,3)))
```

Once the above code is executed, you can call your function `myplot` as follows:

```python
myplot()    #call with default argument f=x^2
myplot(x^3) #call function setting parameter f=x^3
```

To change this into an interactive cell, simply preface the function with `@interact`.

#### Example: An Interactive Cell
```python
@interact
def myplot(f=x^2):
    show(plot(f,(x,-3,3)))
```
When the above code is executed, the output is now a cell with an editable text box, labeled $f$ and containing `x^2`, along with the graph of $f(x)=x^2$.  The value `x^2` can be changed to any valid expression and the graph will automatically update in the cell.

Note that we have still defined a function named `myplot` that we can call on its own, separate from the interactive cell.  In many cases, we are simply trying to create an interactive cell and not define a stand-alone function.  In such cases, we can name the function `_`, which is a convention for defining a function with a "throw-away" name.

Let's add some complexity to our function by adding some parameters for the lower and upper bounds of the x-interval over which we are graphing.

```python
@interact
def _(f=('$f(x)=$', x^2), a=('x-min:', -3), b=('x-max:', 3)):
    show(plot(f,(x,a,b)))
```

**The output is:**
<p align="center">
  <img src="./Images/Section7Images/section7_interactImage1.png" alt="A screenshot of the @interact cell" width="450">
</p>

Note that each parameter to the function becomes a control that the user can interact with in the interactive cell.  For each control, we can pass the pair `('label', default_value)`.  There are many different types of controls that are available, and depending upon the type of the value, there is a default control type if one is not specified.  In our example, the rule of the function has a text box control and the values $a$ and $b$ have a slider control.

We can specify the type of control we want for each parameter.  In the following code, we specify an `input_box` for $f$, and specify the width of the text box.  Then, instead of parameters $a$ and $b$, we have a `range_slider` whose arguments are `vmin, vmax, step_size, default, label, display_value`.  Note that many of these arguments have a default value, so if none is set, default values will be assigned.  So, for example, since we did not define the `step_size` in our `range_slider`, the default value of 1 will be assigned.  In addition to these changes, we have added some controls for shading, the color of the plot, and whether or not the axes should be shown. 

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
  <img src="./Images/Section7Images/section7_interactImage2.png" alt="A screenshot of the @interact cell" width="450">
</p>

Here is a summary of the various control types along with examples of how to use them.

## Control Types

| Control | What you get | Key arguments (with defaults) |
|---|---|---|
| `slider` | One-handle slider | `vmin, vmax=None, step_size=None, default=None, label=None, display_value=True` |
| `range_slider` | Two-handle slider | `vmin, vmax, step_size, default, label, display_value` |
| `checkbox` | On/off box | `default=True, label=None` |
| `selector` | Dropdown or buttons | `values, label=None, default=None, nrows=None, ncols=None, width=None, buttons=False` |
| `input_box` | Text field | `default=None, label=None, type=None, width=80, height=1` |
| `input_grid` | Grid of text fields | `nrows, ncols, default=None, label=None, to_value=None, width=4` |
| `color_selector` | Color picker | `default=(0,0,1), label=None, widget=None, hide_box=False` |
| `text_control` | Displayed text, not an input | The text to show |

### `slider` and `range_slider`

```python
slider(5, 20)                      # integer slider
slider(5, 20, 0.5)                 # decimal steps
slider([sin, cos, tan])            # slide through a list of values
range_slider(-3, 3, default=(-1, 1))
```

- `range_slider` gives your function a pair, so use `zoom[0]` and `zoom[1]`.
- `range_slider` does **not** accept rational step sizes such as `1/3`. Use decimals.


### `selector`

```python
selector(['sin', 'cos'], label="function")
selector(range(5), buttons=True, default=4)
selector([(1, "one"), (2, "two")])       # (value, label) pairs
```

### `input_box`

```python
input_box(x^2, label="f(x)", width=20)   # evaluated as math
input_box("hello", type=str)             # kept as a string
input_box("4+5", type=float)             # 9.0
```

`height` greater than 1 gives a multi-line box.

### `input_grid`

This is useful for Linear Algebra:

```python
input_grid(2, 2, default=[[1, 2], [3, 4]], to_value=matrix, label="A")
```

## Shorthand

| You write | You get |
|---|---|
| `(0, 10)` | Slider |
| `(3, (0, 10))` | Slider starting at 3 |
| `("n", (0, 10))` | Slider labeled "n" |
| `True` or `False` | Checkbox |
| `[1, 2, 3]` | Dropdown |
| `"sin(x)"` | Text box, value is a string |
| `sin(x)` | Text box, value is evaluated |
| `matrix([[1,2],[3,4]])` | Grid of input boxes |
| `Color('red')` | Color picker |


## Other Features

- **Manual updating:** add `auto_update=False` to get a button, so slow computations run only when you click.
- **Layout:** `@interact(layout=dict(top=[['k']], left=[['field']], bottom=[['y0']]))` places controls by parameter name.  Note that `left` and `right` don't create columns - their rows are simply stacked.

At the time of this writing, the layout options only work when code is either embedded in a webpage or run from SageMathCell.  In particular, the layout is ignored in a Jupyter Notebook file. You can see an explanation for why this is and possible work-arounds at: [https://ask.sagemath.org/question/47120/interact-layout-in-jupyter-notebook/](https://ask.sagemath.org/question/47120/interact-layout-in-jupyter-notebook/).

Also realize that even when embedding in a webpage, the SageMath layout option is very rudimentary.  If you want to fine-tune your layout, you will likely need to use custom CSS and directly edit your `.html` file for layout. Unless you're already familiar with these items, it's a lot of work.  

## Finished Example

To finish the example we've begun, let's add a layout and turn off automatic updates.  If you run this in a [SageMathCell](https://sagecell.sagemath.org/), you will see the controls placed according to our layout.  Additionally, changes to a control won't take effect until the "Update" button is pressed.  The exception is the text box, which also updates when you press Enter or click.

```python
@interact(layout=dict(top=[['f', 'color']],
left=[['axes'],['fill']],
bottom=[['zoom']]))
def _(f=input_box(x^2,width=20,label="f(x)="),
color=color_selector(widget='colorpicker', label="Color:"),
axes=True,
fill=True,
zoom=range_slider(-5, 5, default=(-3,3),step_size=.25, label="[xMin,xMax]"), auto_update=False):
    show(plot(f,(x, zoom[0], zoom[1]), color=color, axes=axes,fill=fill))
```

## Embedding in a Webpage

If you load [exampleInteract.html](./html/exampleInteract.html) in a web browser and then click on "View Source", you can see how to embed an `@interact` in your webpage.

### Some Comments, Tips, and Tricks Regarding the Code:
1. In the `<head>` section of your page, include the line `<script src="https://sagecell.sagemath.org/static/embedded_sagecell.js"></script>`.  This will automatically load the necessary JavaScript and CSS for the SageMath @interact functionality.
2. In the `<head>` section, include the following code, which turns every element with the class `<interact-class-name>` into a SageMath cell with these options.

   ```html
   <script>
       sagecell.makeSagecell({
           inputLocation: '.<interact-class-name>',
           evalButtonText: 'Activate',
           autoeval: true, // Automatically runs the @interact on page load
           hide: ['editor', 'evalButton', 'permalink'] // Optional: hides code editor for a cleaner UI
       });
   </script>
   ```

3. In the body of your `.html` page, to embed your interactive SageMath Cell, include:

    ```html
    <div class="<interact-class-name>">
    <script type="text/x-sage">
    @interact(layout=dict(top=[['f', 'color']],
    left=[['axes'],['fill']],
    bottom=[['zoom']]))
    def _(f=input_box(x^2,width=20,label="f(x)="),
    color=color_selector(widget='colorpicker', label="Color:"),
    axes=True,
    fill=True,
    zoom=range_slider(-5, 5, default=(-3,3),step_size=.25, label="[xMin,xMax]"), auto_update=False):
        p = plot(f,(x, zoom[0], zoom[1]), color=color, axes=axes,fill=fill)
        show(p, figsize=[4,2])
    </script>
    </div>
    ```
    Note that the `<div>` tag can also be a `<section>` tag or something similar.  Be careful - the SageMath/Python code is very picky about indentation.  So, the Python code inside the `<script type="text/x-sage">` tag must start in column 0.  Any extra indentation causes an indentation error, even if the surrounding HTML (such as the `<div>` tag) is indented.

4. To control the size of the graphs in the SageMath Cell, you can use the option `figsize=[width, height]` in the `show` command, as in `show(p, figsize=[4,2])`.  The width and height are approximately the size of the image in inches.

5. The `layout` option controls where each control and the plot appear.  It works in SageMathCell and in embedded pages, but it is ignored in a Jupyter Notebook.  The rules are:

   - The layout is a **list of rows**.  Each row is a list of parameter names, written as strings.  Rows are displayed from top to bottom.
   - The special name `'_output'` stands for the plot (the output).  If you don't list it, the output is placed after your rows.
   - Within a row, you can give an item a relative width with a pair `(name, width)`.  The widths are whole numbers and are shared out across the row.  For example, `('f', 2), ('color', 1)` gives `f` two-thirds of the row.
   - Use `None` for a blank cell, as in `(None, 2)`.  Blank cells push items to the left or right.
   - To make items in different rows line up, use the same widths in each row.
   - Any control that you don't list is placed in its own row after all the others.  Each name may appear only once.
   - If you set `auto_update=False`, the Update button is a control named `'auto_update'`, so you can place it in the layout too.
   - A dictionary such as `dict(top=..., bottom=...)` is also accepted.  `top` rows come first and `bottom` rows come last, but other keys such as `left` and `right` don't create side-by-side columns.  Their rows are simply stacked.

   For example, the following puts `f` and `color` on one row and `axes` and `fill` on the next, with the second items lined up.  The plot comes next, then the `zoom` slider, and then the Update button.  The rest of the function is the same as above.

   ```python
   @interact(layout=[[('f', 2),    ('color', 2), (None, 1)],
                     [('axes', 2), ('fill', 2),  (None, 1)],
                     ['_output'],
                     ['zoom'],
                     ['auto_update']])
   ```

## Further Research and Examples

- [Sage Quickstart on Interactive Plots](https://doc.sagemath.org/html/en/prep/quickstarts/interact.html)

- [SageMath Wiki Interact Collection](https://wiki.sagemath.org/interact/): The main community-maintained directory featuring 20 topic pages—including algebra, calculus, cryptography, fractals, and graph theory—with ready-to-paste code for Jupyter notebooks and Sage cells.

-[UTMOST Sage Cell Repository](https://sage-cell-repository.wikidot.com/interacts-index): A structured catalog of reusable, interactive Sage cells categorized by mathematical subject and tagged for instructors and students to run or embed directly into web pages.

<!-- NAV START -->

---

[← Previous: Beyond Calculus II](Section6.md) | [Contents](index.md)

<!-- NAV END -->
