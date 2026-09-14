# Chapter 1

Sage Math can be used as a simple calculator (similar to Wolfram Alpha).  You enter commands, Sage will interpret your command and execute.  You do this via the SageCell Server at <a href="https://sagecell.sagemath.org"> https://sagecell.sagemath.org </a>.  Follow the link and experiment, hitting the "Evaluate" button after each command (or typing shift+Enter).

### Some Quick Examples to Get Familar
1.  `2+3`  &emsp; //evaluate 2 + 3
2.  `10_000*(1+.12)^3` or `10_000*(1+.12)**3` &emsp; //$10,000 earning 12% compounded annually.  The `^` or `**` may be used to denote an exponent.  Also, note the underscore instead of a comma.  The underscore may be ommitted, but can be added for readability.  Using a comma as a place seperator in a number will cause a syntax error.
3.  `sqrt(144)`
4.  `sqrt(8)`
5.  `N( sqrt(8) )`  OR  `n( sqrt(8) )`  &emsp; The N/n function will convert what is inside the parenthesis to a real number (if possible).
6.  `sqrt(3.4)` &emsp; Using decimal input causes Sage to assume you want a decimal output (approximated if necessary).
7.  `n(e)`   &emsp; `e` is a built-in constant
8.  `n(2*pi, digits=3)`  &emsp;  

### Some Additional Built-In Functions

1.  Some other useful built-in math functions:  `sin( )`, `cos( )`, `tan( )`, `cot( )`, `csc( )`, `sec( )`.  For each of these trigonometric functions, there is a built-in corresponding trig function (e.g. `arcsin()` or `asin()` ).
3.  `log( )` is used for the **natural logarithm** .
4.  To change the base, use a 2nd argument.  For example, try `log(100, 10)` and `log(8,2)`.
5.  Many functions have optional arguments.  For example, try the following four different square-root commands:  `sqrt(4)`, `sqrt(4, all=True)`, `sqrt(-4)`, `sqrt(-4, all=True)`

## Basic Graphing


