# Section 1:  The Basics Using the SageCell Server

SageMath is an open source computer algebra system.  There are 3 ways to interact with Sage that I will discuss throughout this document:  **(1)** the SageCell server can be used (for free), and is similar to Wolfram Alpha in that the user goes to a wepage ([SageMath Cell](https://sagecell.sagemath.org/)), enters one or more commands on that page, executes those commands (via SageMath that lives on a server somewhere), and then the output is displayed on the screen.  Outputted graphs, etc. can be copied and pasted into documents, etc.  The biggest benefit of the SageCell server is its simplicity.  There is no software to install, no additional tools to connect, no configuration issues, etc.  The downside is that your input is not persistent. You essentially have a single execution group and no way to save (other than copy and paste into another file or use the permalink, neither of which is very practical for large files) your work.  **(2)**  Another option is to download and install SageMath and associated tools (once again, for free) onto your own computer.  Running from your own computer allows you to save your work.  You can work from the command-line (similar to SageCellServer) or you can work via tools like Jupyter Notebook.  The benefit is you are able to work offline and able to work with tools like Jupyter Notebook that allow you to save and share your work.  The downside is that installing SageMath and the associated tools can be a little intimidating.  **(3)**  Finally, a 3rd option is to use CoCalc (available in both free and paid versions).  CoCalc gives the user a workspace in the cloud with access to tools like Jupyter notebook and access to servers that run SageMath.  In other words, with a CoCalc account, the user doesn't need to install any tools on their own machine, but instead works on these tools in the cloud. Additionally, these workspaces can be shared (similar to GoogleDocs or github) allowing easy collaboration. In this section, we will use the SageCell server to learn and experiment with the basic functionality and syntax of SageMath.  In section 2 I will discuss how to get started CoCalc and point you to resources that explain how to install SageMath on your own machine.  After that, in subsequent sections we will take a deeper dive into SageMath capabilities.  The [SageMath Help Page](https://www.sagemath.org/help.html) contains a lot of useful information, including instructions on how to install SageMath on your personal machine and also how to get started with CoCalc.  Most of the information in these pages was learned from Gregory Bard's excellent text [Sage for Undergraduates](http://www.sageforundergraduates.org/index.html) along with many interactions with [SageMath Documentation](https://doc.sagemath.org/html/en/index.html), Google searches, and interactions with Claude Code.

## SageMathCell

SageMathCell is a web interface to SageMath and allows you to use SageMath as a simple calculator (similar to Wolfram Alpha).  You enter one or more Sage commands into the web interface and SageMath will interpret your commands and execute.  To get started, go to <a href="https://sagecell.sagemath.org"> https://sagecell.sagemath.org </a>, type in one or more Sage commands, and then hit the "Evaluate" button (or type shift+Enter). 

### Some Quick Getting Started Examples

Try typing each of the following commands into the SageCell server.  Hit Shift+Enter to evaluate.

1.  
    ```python
    2+3    # evaluate 2 + 3
    ```

2.  
    ```python
    # $10,000 earning 12% compounded annually.  The ^ or ** may be used to denote an exponent.
    10_000*(1+.12)^3
    # or
    10_000*(1+.12)**3
    ```

3.  
    ```python
    sqrt(144)
    ```

4.  
    ```python
    sqrt(8)
    ```

5.  
    ```python
    # The N/n function will convert what is inside the parenthesis to a real number (if possible).
    N( sqrt(8) )
    # OR
    n( sqrt(8) )
    ```

6.  
    ```python
    # Using decimal input causes Sage to assume you want a decimal output (approximated if necessary).
    sqrt(3.4)
    ```

7.  
    ```python
    n(e)    # e is a built-in constant
    ```

8.  
    ```python
    n(2*pi, digits=3)    # round to 3 significant digits
    ```

9.  
    ```python
    n(2*pi, prec=20)    # precision in bits.  20 is about 6.0 decimal digits.
    ```

### Numeric vs. Symbolic Computations

When doing computations, Sage will treat fractions symbolically, whereas decimal numbers (numbers with decimal point explicitly included) will be treated numerically.  To see this, try executing the code below.  Note that in the `print` commands, the argument is evaluated and the result is what is printed.  What is printed will be either symbolic or numeric based upon the format of the input.

#### Examples: 

```python
a = 2/5
b = .4
print(a + 7/9)    # prints: 53/45
print(b + 7/9)    # prints: 1.17777777777778
print( 4*a + log(7) )    # prints: log(7) + 8/5
print( 4*a + log(7.0) )    # prints: 3.54591014905531
print( 4*a + log(e^5) )    # prints: 33/5
print( 4.0*a + log(e^5) )    # prints: 6.60000000000000
```



### Some Additional Built-In Functions

1.  Some other useful built-in math functions:  `sin( )`, `cos( )`, `tan( )`, `cot( )`, `csc( )`, `sec( )`.  For each of these trigonometric functions, there is a built-in corresponding trig function (e.g. `arcsin()` or `asin()` ).
3.  `log( )` is used for the **natural logarithm** .
4.  To change the base, use a 2nd argument.  For example, try `log(100, 10)` and `log(8,2)`.
5.  Many functions have optional arguments.  For example, try the following four different square-root commands:  `sqrt(4)`, `sqrt(4, all=True)`, `sqrt(-4)`, `sqrt(-4, all=True)`

## Basic Graphing

You can draw simple 2-D graphs in Sage using the `plot` command.  By default, you **must use x** as the independent variable.  There are ways to use a different variable that will be discussed later, but for now we will stick with using *x* as the independent variable.

### Graphing Examples Using `plot`

```python
plot(x^3 - 2*x)    # note the "*".  Implied multiplication not allowed.
plot(x^3 - 2*x, -2, 2.5)    # set domain
plot(x^3 - 2*x, -2, 2.5, ymin = -5, ymax = 10)    # constrain the range
plot( 5/( (x+1)^2 *(x-1) ), -3, 3 )    # Graph with asymptotes.  The default range will often produce a bad viewing window.

# constrain the range for a better viewing window. Note that the asymptote
# at x = 1 is merely the plot connecting two points across a discontinuity.
# This is why the asymptote at x = -1 is not being drawn.
# To detect and draw asymptotes, see subsequent two examples.
plot( 5/( (x+1)^2 *(x-1) ), -3, 3, ymin=-15, ymax=15 )

# Detect discontinuities -- points won't be connected across discontinuities.
plot( 5/( (x+1)^2 *(x-1) ), -3, 3, ymin=-15, ymax=15, detect_poles = True )

# Detect asymptotes and draw them in.  Note that Sage is not smart enough
# to detect the asymptote at x=-1.  We'll learn how to add in this
# asymptote a bit later.
plot( 5/( (x+1)^2 *(x-1) ), -3, 3, ymin=-15, ymax=15, detect_poles = 'show' )
```

### Multiple Plots On the Same Axes

In the following examples, we'll plot multiple plots on the same axes.  We'll start by plotting a function along with the tangent line at *x* = 1.

#### Example: Graphing a Function and a Tangent Line

```python
plot( 2*x,-2,2) + plot(x^2+1,-2,2)
plot( 2*x,-2,2, gridlines='minor') + plot(x^2+1,-2,2) + point( (1,2), size = 30)    # Same plot with dot at the point of tangency and gridlines added.
```

We can make the code more readable and easier to edit by assigning each individual plot to a variable and then using the `show' command to combine the plots.

#### Example: Combining Plots and Displaying The Result Using `show`

```python
p1 = plot( 2*x,-2,2, gridlines='minor')
p2 = plot(x^2+1,-2,2)
p3 = point( (1,2), size = 30)
combinedPlot = p1 + p2 + p3
combinedPlot.show()
```


## Matrices

There are two common ways to enter a matrix in Sage.  In the following example, we will assign the same 4x5 matrix to the variables *A* and *B* respectively and print the result.

>**Method 1:**

```python
A = matrix(4, 5, [-1, 2, 1, -5, 6, 0, 0, -1, 1, -5, 1, 3, 3, -1, 0, -1, 5, -1, 0, -1] )    # Assign matrix to variable A
print("Matrix A:")
print(A)    # Display matrix A
```

>**Method 2:**

```python
B = matrix([ [-1, 2, 1, -5, 6], [0, 0, -1, 1, -5], [1, 3, 3, -1, 0], [-1, 5, -1, 0, -1] ] )    # Assign same matrix to variable B
print("Matrix B:")
print(B)
```

<br>

**Important:**  
Note that in Sage, matrix rows and columns start numbering at zero.  So, for example, to obtain the element in matrix **B** at row 1, column 5, we would need to type `B[0][4]`.  Try adding the following code to the SageCell after printing out matrix B.  If you've already deleted the previous code, you'll need to redefine matrix **B** since the SageCell server "clears" its memory between evaluations.

```python
B[0][4]    # Output is 6
B[0][4] + B[3][1]    # Output is 11   (6 + 5)
B[1][5]    # Causes an error -- array index out of bounds
```

Finally, the RREF form of a matrix can be obtained using the `rref()` method.  For example, to print the RREF of matrix *B*, you could execute the command:

#### Example: RREF form of a matrix

```python
print( B.rref() )    # display the RREF of matrix *B*
```

 ## Defining Functions

 In Sage, defining a function is done using the same notation that we use in mathematics.  For example, try the following examples.

 #### Examples:  Defining Functions

**Example 1:**

```python
f(x)=x^3 - x
print("f(2) =", f(2))
```

 **Example 2:**

```python
g(x) = sqrt(1 - x^2)
print("g(0.1) =", g(0.1) )
print("g(1) =", g(1) )
print("g(-0.5) =", g(-0.5) )
```

 **Example 3:**

```python
f(x,y) = (2*x^2 + y)^2
print( "f(1, 2) =", f(1,2))
print( "f(-1, 2) =", f(-1,2))
print( "f(-1, -2) =", f(-1,-2))
```

 <br>

 Once a function is defined, it can be used as an argument to the `plot` function.  See the following examples.

#### Example:  Plotting Functions

```python
f(x)=x^3 - x    # Define f
plot( f(x), -2, 2)    # Plot y = f(x) on [-2,2]
plot( f, -2, 2)    # this works too
plot( f )    # graph y = f(x) on default interval [-1, 1]
```

 <br>
 There are several functions that allow you to work with and manipulate polynomial functions.  

#### Examples: Manipulating Polynomials

Try typing the following into a SageMath cell:

```python
a(x) = 2*x^2 - 10*x + 12
b(x) = x^2 - 8*x + 15
g(x) = a(x)*b(x)
print( g(x) )
print( expand(g(x)) )    # expand as a function
print( g(x).expand() )    # expand as a method
print( factor( a(x) ) )
print( factor( b(x) ) )
print( gcd( (a(x), b(x) ) ) )    # greatest common divisor
print( expand( g(x)*a(x)*b(x) ) )
print( factor( g(x)*a(x)*b(x) ) )
```

## Solving Equations Symbolically

Use the `solve` command to solve an equation symbolically.

```python
# Default variable is *x* and default right-hand-side of equation is 0
solve( x^2 - 2*x - 7 )    # Output: [x == -2*sqrt(2) + 1, x == 2*sqrt(2) + 1]
```

More explicitly, we could have written the following to get the same output:

```python
solve( x^2 - 2*x - 7 == 0, x )
```

<br>

### Declaring Variables

Note that typing the following won't work.

```python
solve( sin(a) == 1, a)
```

The reason the above code doesn't work is because the variable *a* has not been declared.  In Sage, if you introduce a variable whose initial value is unknown, you need to declare it.  Sage assumes *x* is a variable (i.e. it's predeclared), so you do not need to declare *x*, but any other variable will need to be declared.  In the above code, since the value of *a* doesn't have a value initially assigned to it, it needs to be declared as a variable first.  To fix the code above, type:

```python
var('a')    # Declare a as a variable
solve( sin(a) == 1, a)
```

As you might expect, the above solve command only finds the solution $\pi/2$.

Now that we understand variables, let's get Sage to give us the quadratic formula.

#### Example:  Using Sage to Solve $ax^2+bx+c=0$.

```python
var('a b c')    # declare variables a, b, and c
solve(a*x^2 + b*x + c == 0, x)
```

### Solving Systems of Linear Equations

You can solve a system of linear equations using the `solve` command.  The first argument should be a list of equations, and the subsequent arguments are the variables to solve for.

> #### Example 1:  

```python
var('a b')
solve([a+b == 6, a-b == 4], a, b)    # Output:  a == 5, b == 1
```

>#### Example 2:

```python
var('x y z')    # Note, no harm in redeclaring x
solve( [x + y + z == 13, x - y - z == -3, 2*x - y + 4*z == -8], x, y, z)
```

>#### Example 3 (Infinitely Many Solutions):

```python
var('x y z')
solve( [x + y + z == 13, x - y - z == -3, 3*x + y +z == 23], x, y, z)
```

### Techniques for Solving Non-Linear Systems

First consider the equation $x^6 - 21x^5 + 175x^4-735x^3+1624x^2-1764x+720 = 0$.  In Sage, we can solve by typing: 

```python
solve( x^6 - 21*x^5 + 175*x^4-735*x^3 + 1624*x^2-1764*x + 720 == 0, x )
```

The resulting output is:  
>[x == 5, x == 6, x == 4, x == 2, x == 3, x == 1]

We can assign the results of the solve command to a variable in the following way:

```python
answer = solve( x^6 - 21*x^5 + 175*x^4-735*x^3 + 1624*x^2-1764*x + 720 == 0, x )
```

The variable *answer* is a list that stores the **solution equation** as a list element.  We can get the number of solutions using the *len()* function, we can get a particular solution by accessing the list via its index, and we can access the solution value via `answer[index].rhs()` .  Here's an example that shows you how this works:

#### Example:  Working With Solution Sets
> 1.  `answer = solve( x^6 - 21*x^5 + 175*x^4-735*x^3 + 1624*x^2-1764*x + 720 == 0, x )`
> 2. `print( answer )`
> 3. `len(answer)`      `# evaluates to 6 since there are six solutions`
> 4. `answer[0]`      `# evaluates to 'x == 5', the first solution equation in the list`
> 5. `answer[0].rhs()`      `# evaluates to 5, the right-hand side of the solution equation at index 0` 

<br>

**A few things worth mentioning about the code above:**     

1. Sage is built on top of Python, and much of the code above is standard Python code.  For example, the `solve` command returns a list.  The `len()` function is the standard way to get the length of a list in Python.  Furthermore, `answer[0]` is the standard way to get the 1st element in a Python list.  If you don't know how to do something in Sage, often googling how to do that thing in Python can be helpful.
2.  In the code above, lines 3 - 5 are evaluations.  In SageMathCell, only the last line evaluated is output, thus you won't see the output generated by lines 3 & 4.  If you'd like to see the output from those lines, you can enclose each of those lines of code as the argument to either the `print` function or the `show` function.   For example, if you want to output the evaluation of line #3, you would change that line of code to `print( len(answer) )`.  As it turns out, `print(...)` is a Python function and displays to the screen a string representation of the argument.  `show(...)` is a Sage function built on top of Python's print function.  It understands that the user is doing math and so it will often display the output in a more mathematically conducive way.  For example, try changing the `print` on line #2 to a `show` and observe the difference in the output.

Now, let's look at a system of non-linear equations.

#### Example:  Non-Linear System of Equations

Try executing the following code:

```python
var('p q y')
eq1 = p + q == 9
eq2 = q*y + p*x == -6
eq3 = q*y^2 + p*x^2 == 24
eq4 = p == 1
solve( [eq1, eq2, eq3, eq4], p, q, x, y)
```

The result of executing the code above is:

> `[[p == 1, q == 8, x == -4/3*sqrt(10) - 2/3, y == 1/6*sqrt(10) - 2/3],
 [p == 1, q == 8, x == 4/3*sqrt(10) - 2/3, y == -1/6*sqrt(10) - 2/3]]`

 The result is difficult to read, but if we analyze it we realize it is a list of two lists.  Thus, we can use the technique we learned in the last example to print out the number of solutions along with each individual solution on its own line.  We can do this by first changing the final line of code to:

```python
answer = solve( [eq1, eq2, eq3, eq4], p, q, x, y)
```

Then, add the following code:

```python
print("# of solutions = ", len(answer))
print("The Solution Set: ", answer)
print( "Solution #1: ", answer[0] )
print( "Solution #2: ", answer[1] )
```

Or, to make it even easier to read, use `show` instead of `print`:

```python
show("# of solutions = ", len(answer))
show("The Solution Set: ", answer)
show( "Solution #1: ", answer[0] )
show( "Solution #2: ", answer[1] )
```

### Real and Imaginary Solutions

When solving a polynomial equation, Sage will attempt to find all roots.  To see this, try the following:

```python
show( solve( x^8 == 1, x) )
```

To see only the real solutions, we can use the `assume` command to assume that $x$ is a real number:

```python
assume(x, 'real')
show( solve(x^8 == 1) )
forget()    # clear the assumption after the computation
```

To see only the imaginary solutions, we can use the `assume` command again:

```python
assume(x, 'imaginary')
show( solve(x^8 == 1) )
forget()    # clear the assumption after the computation
```


For fun, you can see what the equations for a generic cubic and quartic polynomial look like.  Try the following (be sure to declare your variables):

```python
solve(a3*x^3 + a2*x^2 + a1*x + a0 == 0, x)
```

```python
solve(a4*x^4 + a3*x^3 + a2*x^2 + a1*x + a0 == 0, x)
```

I've heard there is no known formula for a generic 5th degree polynomial equation.  Let's see what Sage does when asked to try:

```python
solve(a5*x^5 + a4*x^4 + a3*x^3 + a2*x^2 + a1*x + a0 == 0, x)
```


### Using Sage to Numerically Solve Equations

As we see above, SageMath might have difficulty solving certain equations symbollically.  For example, if we try to solve the equation $x^5+x^4+x^3-x^2+x-1 = 0$ by typing `solve(x^5+x^4+x^3-x^2+x-1 == 0, x)`, we see that SageMath is unable to solve (it simply outputs the given equation).  If define the function $f(x)= x^5+x^4+x^3-x^2+x-1$ and graph, we see that there is clearly a root between 0 and 1.  SageMath has a function `find_root` that will numerically find a root of a function between two given boundary values.  The form of the command is `find_root( expression, left-bound, right-bound )`.  So, to find the root described above, we could do the following:

```python
f(x)= x^5+x^4+x^3-x^2+x-1
find_root( f(x), 0, 1)
```

The output of running the above code should be `0.7104342557869125`.

Interestingly, the find_root function can take either an expression (as above) or an equation as the first argument.  For example, the equation $4x = 5$ has a single root at 1.25.  Using 1 as the left-bound and 3 as the righ-bound, you could solve this equation in using the `find_root` command in two different ways:

##### Method 1:

```python
find_root(4*x - 5, 1, 3 )
```

##### Method 2:  

```python
find_root( 4*x == 5, 1, 3)
```

## Getting Help from Within Sage

There are a few help features that can be used from within SageMath.  Which options are available to you often depend upon your environment (e.g. SageMathCell, command-line, etc.).  Here are some options that might be available to you.

### Tab Completion   
If you can't quite remember the name of a command, **tab completion** may be helpful.  For example, suppose you can't remember if the root find command is `find_root`, `findroot`, `find_roots`, `rootFind`, or something else.  You can type `find` and then the TAB key.  At that point, a list of choices will pop-up which will hopefully allow you to recognize the correct option.  Note that tab-completion won't work in SageMathCell, but will work in other implementations (e.g. commond-line or within Jupyter Notebook).

### help, ?, and ??

If you type `help(functionName or Sage object/class)`, Sage will give you information about the argument.  For example, try typing `help(solve)`, `help(plot)` or `help(RealField)` to see what happens.  In many environments, you could type `?solve`, `?plot`, or `?RealField` as a short-cut.

Using `??` will allow you to see the source-code.  For example, when running from the command line or from within a platform like Jupyter Notebook, if you type `N??`, sage will open and display the source-code (usually written in Python) for the `N()` function.  Looking at the source code allows one to possibly see how Sage accomplishes a particular mathematical task.

##  Derivatives

Sage can be used to take derivatives and compute integrals.

To take the derivative of a function, use the `diff` command.  Try each of the following in SageCell.

#### Example 1:

```python
diff(x^3-5*x+3,x)
```

#### Example 2:

```python
var('t')
diff( ( sin(2*t) )^2, t)
```

#### Example 3:

```python
var('t')
g(t) = e^(-2*t)
print( "g'(t) = ", diff(g(t), t) )  # prints: g'(t) =  -2*e^(-2*t)
print( "dg/dx = ", diff(g(t),x) )   # prints: dg/dx =  0 
```

#### Example 4:

```python
f(x) = (x-3)*(x-1)*(x+2)
fPrime(x) = diff(f(x), x)
xMin = -3
xMax = 4
yMin = -12
yMax = 15
fPlot = plot( f(x),xMin, xMax, ymin = yMin, ymax = yMax, color='black', thickness = 1.5)
fPrimePlot = plot(fPrime(x), xMin, xMax, color = 'red', thickness = 2)
combinedPlot = fPlot + fPrimePlot
combinedPlot.show()
```

#### Example 5 (Higher Order Derivatives):

```python
f(x) = x^3 - 5*x^2
print( "f'(x) =", diff( f(x), x) )
print( "f''(x) =", diff( f(x), x, 2) )
print( "f'''(x) =", diff( f(x), x, 3) )
print( "f^(4)(x) =", diff( f(x), x, 4) )
```

## Integrals

There are three types of integrals that can be done in Sage:  a numerical approximate integral, an exact definite integral, and an indefinite integral.  The following examples demonstrate how to perform each type of integral.

#### Example 1: The Indefinite Integral

```python
integral(4*x+3,x)
```

Note that when you execute example 1, the output is `2*x^2 + 3*x`. Sage **does not** output the "+ C".  It is up to the user to realize that the output is in fact a family of functions, and where relevant, choose the appropriate value of C.  Note also that because Sage treats the output as a single function and not a family of functions, it is possible to do the following:

```python
f(x) = integral(4*x+3,x)
f(4) # the output is 44
```

#### Example 2: The Definite Integral

```python
integral( 2*x, x, 0, 3) # integrate from 0 to 3
```

### Numeric Integration

To perform a numeric integration, use the command `numerical_integral( f(x), lower, upper)`.  Sage will output a pair of numbers -- the first is an approximate value for the definite integral and the second number is an error bound.

> ### Example 3 (Numeric Integration):

```python
f(x)=8*e^(-x/5)*x^7
exactSoln = integral(f(x),x, 1, 3)
exactHighPrecision = N(exactSoln, digits = 35)
numericSoln = numerical_integral(f(x), 1, 3)

print( "f(x) = e^(-x^3)*sin(x^2)")
print( "Integral of f(x) from 1 to 3 exact:", exactSoln )
print( "Integral of f(x) from 1 to 3 numeric:", numericSoln )
print( "Error Bound: ", N( numericSoln[1] ) )
print( "Actual Error: ", N(abs( exactHighPrecision - numericSoln[0] )) )
```


## Miscellaneous Integration Facts/Items

### Partial Fractions

Note that to integrate a function like $f(x) = \frac{x^3-x}{x^2+5x+6}$  by hand, one would use the method of partial fractions.  While Sage will have no problems integrating this function using the `integral` command, it's worth noting that you can get the partial fraction expansion of $f$ by typing `f.partial_fraction()`.

### Improper Integrals

Note that the function $f(x)=\frac{1}{x^2}$ is not continuous at $x=0$ and that the following integral diverges: $\int_{-1}^{1} \frac{1}{x^2} \,dx$.  Sage will often recognize this fact if you in fact try to integrate.  To see what happens, try the following:

#### Example:  A Divergent Integral

```python
integral(1/x^2,x,-1,1)
```

Depending upon your environment, different things may happen.  For example, in SageMathCell this causes a runtime exception.  If you're running Sage from the command-line, the message `ValueError: Integral is divergent.` is the output of the command.  Regardless of the environment, Sage recognizes that this integral should not be evaluated.  Be aware that `numerical_integral` may not recognize the integral as divergent.  For example, when computing the given integral using `numerical_integral` instead of `integral`, the following was output: `(23211.919887763896, nan)`.  While the error bound gives an indication that this is a dangerous integral, there is nothing as dramatic as the ValueError message or runtime error that occurs with `integral`.

### Limits at Infinity

To compute a limit at infinity, use "oo" (two lower-case o's) or "-oo" for infinity and -infinity.

#### Example 1: Limits at Infinity

```python
print( "integral( 1/x^3,x,1,oo) = ", integral( 1/x^3,x,1,oo)  )
print("")
print( "integral( e^(-x^2),x, -oo,oo) = ", integral( e^(-x^2),x, -oo,oo)  )
```

### Definite Integrals with Variable Limits of Integration

Consider the following integral:  $\int_{1}^{x} t^2\ dt$ .  This integral is simple enough to compute in Sage as follows:

```python
var('t')
integrate(t^2,t,1,x)
```

In this case, the correct result `1/3*x^3 - 1/3` is output.  Note, however, that the following causes a problem:

#### Example -- This Doesn't Work

```python
var('t')
integral(1/t^2,t,1,x)
```

Here, we are trying to compute $\int_{1}^{x} \frac{1}{t^2}\ dt$.  If you look at the error message output (look at the end -- that's usually where the useful information is), you'll see the message: 

>"ValueError: Computation failed since Maxima requested additional constraints; using the 'assume' command before evaluation *may* help (example of legal syntax is 'assume(x-1>0)', see 'assume?' for more details)
> Is x-1 positive, negative or zero?"

The error message clues us in on the fact that the given definite integral is improper for certain values of *x*, in this case for $x \leq 0$.  This happens because as t -> 0, the integrand blows up.  However, if we assume the upper-bound is to the right of the lower-bound (i.e. x > 1), this clearly won't happen.  We can get Sage to compute this integral by explicitly stating that we are assuming that $x > 1$ using the `assume` command.

#### Example -- Fixed

```python
var('t')
assume( x>1 )
integral(1/t^2,t,1,x)
```


## Summary

In this section we learned about SageMath, how to do basic computations, draw simple graphs, and got a general understanding of the language philosophy and structure.  In subsequent sections, we will learn how to use CoCalc, which will allow us to create Sage worksheets that can be saved, edited, and shared.  Additionally, we will take a deeper dive into graphing and other aspects of Sage.  Down below is a list of useful references I have found through my work.  Several of the examples and information from these sources have been incorporated into this document.


##  List of Useful References

The following is a list of useful online documentation, tutorials, and references:

1.  [Sage Help And Support Page](https://www.sagemath.org/help.html):  Includes a useful "Tour of Sage" along with several tutorials based upon various themes.
2.  [Sage Installation Guide](https://doc.sagemath.org/html/en/installation/index.html):  Includes installation guides for various operating systems along with information on how to run Sage in the cloud.
3.  [Gregory Bard's Sage Resources Page](http://www.gregory-bard.com/Sage.html) -- includes a link to a .pdf copy of his text along with links to many other useful sources.
4.  [SDSU Sage Tutorial](https://mosullivan.sdsu.edu/Teaching/sdsu-sage-tutorial/index.html)

<!-- NAV START -->

---

[Contents](index.md) | [Next: CoCalc and Installing →](Section2.md)

<!-- NAV END -->
