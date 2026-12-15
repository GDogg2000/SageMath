# SageMath Notes

In the Fall of 2026, I embarked on a journey to learn enough about SageMath so that I could use it as a replacement to Maple, which I had lost access to.  Knowing how easy it is to forget things that one has learned, I decided to keep notes about what I learned for future reference.  I also tried to write in such a way so that someone else who doesn't know anything about SageMath could use these notes as a starting point.  If you prefer, you can access a pdf version of this document at [https://gdogg2000.github.io/SageMath/SageMathNotes.pdf](https://gdogg2000.github.io/SageMath/SageMathNotes.pdf).

## Contents

<!-- TOC START -->

### 1. [The Basics Using the SageCell Server](Section1.md)

- [SageMathCell](Section1.md#sagemathcell)
  - [Some Quick Getting Started Examples](Section1.md#some-quick-getting-started-examples)
  - [Numeric vs. Symbolic Computations](Section1.md#numeric-vs-symbolic-computations)
  - [Some Additional Built-In Functions](Section1.md#some-additional-built-in-functions)
- [Basic Graphing](Section1.md#basic-graphing)
  - [Graphing Examples Using `plot`](Section1.md#graphing-examples-using-plot)
  - [Multiple Plots On the Same Axes](Section1.md#multiple-plots-on-the-same-axes)
- [Matrices](Section1.md#matrices)
- [Solving Equations Symbolically](Section1.md#solving-equations-symbolically)
  - [Declaring Variables](Section1.md#declaring-variables)
  - [Solving Systems of Linear Equations](Section1.md#solving-systems-of-linear-equations)
  - [Techniques for Solving Non-Linear Systems](Section1.md#techniques-for-solving-non-linear-systems)
  - [Real and Imaginary Solutions](Section1.md#real-and-imaginary-solutions)
  - [Using Sage to Numerically Solve Equations](Section1.md#using-sage-to-numerically-solve-equations)
- [Getting Help from Within Sage](Section1.md#getting-help-from-within-sage)
  - [Tab Completion](Section1.md#tab-completion)
  - [help, ?, and ??](Section1.md#help--and-)
- [Derivatives](Section1.md#derivatives)
- [Integrals](Section1.md#integrals)
  - [Numeric Integration](Section1.md#numeric-integration)
- [Miscellaneous Integration Facts/Items](Section1.md#miscellaneous-integration-factsitems)
  - [Partial Fractions](Section1.md#partial-fractions)
  - [Improper Integrals](Section1.md#improper-integrals)
  - [Limits at Infinity](Section1.md#limits-at-infinity)
  - [Definite Integrals with Variable Limits of Integration](Section1.md#definite-integrals-with-variable-limits-of-integration)
- [Summary](Section1.md#summary)
- [List of Useful References](Section1.md#list-of-useful-references)

### 2. [Using CoCalc and Installing on Your Own Machine](Section2.md)

- [CoCalc](Section2.md#cocalc)
- [Installing on Your Own Machine](Section2.md#installing-on-your-own-machine)
  - [WSL Set-Up on Windows 11 Machine, Jupyter Notebook in VS Code, Running VS Code *inside* WSL](Section2.md#wsl-set-up-on-windows-11-machine-jupyter-notebook-in-vs-code-running-vs-code-inside-wsl)

### 3. [Graphing in Sage](Section3.md)

- [Plot Drawing Order](Section3.md#plot-drawing-order)
- [Gridlines and Graph Frames](Section3.md#gridlines-and-graph-frames)
- [Tickmark Labeling](Section3.md#tickmark-labeling)
- [Simple Graphs That Produce Error Messages and Possible Fixes](Section3.md#simple-graphs-that-produce-error-messages-and-possible-fixes)
- [Adding Arrows and Text to Label Graph Features](Section3.md#adding-arrows-and-text-to-label-graph-features)
- [Dotted and Dashed Lines Using `linestyle` Option](Section3.md#dotted-and-dashed-lines-using-linestyle-option)
- [Polar Plots](Section3.md#polar-plots)
- [Graphing Implicit Functions](Section3.md#graphing-implicit-functions)
- [Contour Plots & Density Plots](Section3.md#contour-plots--density-plots)
  - [Contour Plots](Section3.md#contour-plots)
  - [Adding Color To Contour Plots](Section3.md#adding-color-to-contour-plots)
  - [Density Plots](Section3.md#density-plots)
- [Other Types Of Plots](Section3.md#other-types-of-plots)
- [Log-Log and Semi-Log Plots](Section3.md#log-log-and-semi-log-plots)

### 4. [3-D Plots in SageMath](Section4.md)

- [Plotting Functions with `plot3d`](Section4.md#plotting-functions-with-plot3d)
  - [Frame and Axes](Section4.md#frame-and-axes)
- [Plotting Using `implicit_plot3d`](Section4.md#plotting-using-implicit_plot3d)
- [3D Parametric Plots](Section4.md#3d-parametric-plots)

### 5. [Course Specific Applications: Precalculus through Integral Calculus](Section5.md)

- [Precalculus](Section5.md#precalculus)
  - [Defining Expressions vs. Defining Functions](Section5.md#defining-expressions-vs-defining-functions)
  - [Defining and Graphing Piecewise Functions](Section5.md#defining-and-graphing-piecewise-functions)
  - [Piecewise Plots with Discontinuities](Section5.md#piecewise-plots-with-discontinuities)
  - [Graphing Functions With Endpoints Clearly Indicated](Section5.md#graphing-functions-with-endpoints-clearly-indicated)
  - [Labeling Endpoints](Section5.md#labeling-endpoints)
  - [Controlling Tickmarks on the Axes](Section5.md#controlling-tickmarks-on-the-axes)
- [Differential and Integral Calculus](Section5.md#differential-and-integral-calculus)
  - [Computing the Derivative Function and the Derivative at a Point](Section5.md#computing-the-derivative-function-and-the-derivative-at-a-point)
  - [Computing the Indefinite and Definite Integral](Section5.md#computing-the-indefinite-and-definite-integral)
  - [Numerical Integrals](Section5.md#numerical-integrals)
  - [Visualizing the Definite Integral](Section5.md#visualizing-the-definite-integral)
  - [Shading the Area Between Two Curves.](Section5.md#shading-the-area-between-two-curves)
  - [Plotting Surfaces and Volumes of Revolution](Section5.md#plotting-surfaces-and-volumes-of-revolution)

### 6. [Course Specific Applications Beyond Calculus II](Section6.md)

- [Vectors, Dot Products, and Cross Products. Plotting Vectors and Planes.](Section6.md#vectors-dot-products-and-cross-products--plotting-vectors-and-planes)
  - [Example: Defining Vectors, Addition, Subtraction, and Scalar Multiplication](Section6.md#example-defining-vectors-addition-subtraction-and-scalar-multiplication)
  - [Example: Dot Product and Cross Product](Section6.md#example-dot-product-and-cross-product)
  - [Example: Matrix Times a Vector](Section6.md#example--matrix-times-a-vector)
  - [Example: Finding a Vector Normal to the Plane and Drawing the Picture](Section6.md#example--finding-a-vector-normal-to-the-plane-and-drawing-the-picture)
- [Sequences and Series](Section6.md#sequences-and-series)
  - [Defining a Sequence and Finding the Limit](Section6.md#defining-a-sequence-and-finding-the-limit)
  - [Finite Sums and Plotting Sequences](Section6.md#finite-sums-and-plotting-sequences)
  - [Finite and Infinite Series](Section6.md#finite-and-infinite-series)
  - [Taylor Series](Section6.md#taylor-series)
  - [Taylor Series Examples](Section6.md#taylor-series-examples)
- [Partial Derivatives](Section6.md#partial-derivatives)
- [Double Integrals](Section6.md#double-integrals)
- [Differential Equations](Section6.md#differential-equations)
  - [Slope Fields and Vector Fields](Section6.md#slope-fields-and-vector-fields)
  - [Solving Differential Equations Using `desolve(...)`](Section6.md#solving-differential-equations-using-desolve)
  - [Plotting Solutions Along With the Slope-Field](Section6.md#plotting-solutions-along-with-the-slope-field)
  - [Laplace Transform](Section6.md#laplace-transform)
- [Linear Algebra](Section6.md#linear-algebra)
  - [Creating Objects. Basic Tools.](Section6.md#creating-objects--basic-tools)
  - [Row Operations](Section6.md#row-operations)
  - [Matrix Algebra and Matrix Operations](Section6.md#matrix-algebra-and-matrix-operations)

### 7. [Interactive Cells](Section7.md)

- [Control Types](Section7.md#control-types)
  - [`slider` and `range_slider`](Section7.md#slider-and-range_slider)
  - [`selector`](Section7.md#selector)
  - [`input_box`](Section7.md#input_box)
  - [`input_grid`](Section7.md#input_grid)
- [Shorthand](Section7.md#shorthand)
- [Other Features](Section7.md#other-features)
- [Finished Example](Section7.md#finished-example)
- [Embedding in a Webpage](Section7.md#embedding-in-a-webpage)
  - [Some Comments, Tips, and Tricks Regarding the Code](Section7.md#some-comments-tips-and-tricks-regarding-the-code)
- [Further Research and Examples](Section7.md#further-research-and-examples)

<!-- TOC END -->

## Demo

- [Interactive cells embedded in a web page](html/exampleInteract.html)
