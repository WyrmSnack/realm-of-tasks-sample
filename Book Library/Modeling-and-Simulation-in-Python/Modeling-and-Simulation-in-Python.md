# Modeling and Simulation in Python

## Synopsis

Modeling and Simulation in Python: An Introduction for Scientists and Engineers by Allen B. Downey is a practical introduction to computational modeling using Python. The book teaches how to build mathematical models of physical systems, implement them in Python, and use simulation to explore their behavior. It covers discrete systems, first-order differential equations, second-order systems, optimization, and case studies from various domains including epidemiology, thermal systems, and mechanics. The book emphasizes hands-on learning with Jupyter notebooks and provides exercises to reinforce concepts. It's designed for scientists and engineers who want to use Python for modeling and simulation.

## Table of Contents

**Acknowledgments**  xvii

**Introduction**  xix
- Who Is This Book For?  xx
- How Much Math and Science Do I Need?  xx
- How Much Programming Do I Need?  xxi
- Book Overview  xxi
- Teaching Modeling  xxiv
- Getting Started  xxv
  - Installing Python  xxv
  - Running Jupyter  xxvi
- Suggestions and Corrections  xxvi

**PART I: DISCRETE SYSTEMS**

**1. Introduction to Modeling**  3
- The Modeling Framework  3
- Testing the Falling Penny Myth  5
- Computation in Python  6
  - False Precision  7
  - Computation with Units  8
- Summary  10
- Exercises  11

**2. Modeling a Bike Share System**  15
- Our Bike Share Model  15
- Defining Functions  17
- Print Statements  18
- if Statements  19
- Parameters  21
- for Loops  22
- TimeSeries  22
- Plotting  24
- Summary  24
- Exercises  25
- Under the Hood  25

**3. Iterative Modeling**  27
- Iterating on Our Bike Share Model  27
- Using More Than One State Object  28
- Documentation  29
- Dealing with Negative Bikes  30
- Comparison Operators  31
- Introducing Metrics  32
- Summary  33
- Exercises  33

**4. Parameters and Metrics**  35
- Functions That Return Values  35
- Loops and Arrays  37
- Sweeping Parameters  38
- Incremental Development  40
- Summary  40
- Exercises  41
- Challenge Exercises  41
- Under the Hood  42

**5. Building a Population Model**  43
- Exploring the Data  44
- Absolute and Relative Errors  47
- Modeling Population Growth  48
- Simulating Population Growth  50
- Summary  51
- Exercise  52

**6. Iterating the Population Model**  53
- System Objects  53
- A Proportional Growth Model  56
- Factoring Out the Update Function  57
- Combining Birth and Death  58
- Summary  59
- Exercises  60

**7. Limits to Growth**  61
- Quadratic Growth  61
- Net Growth  62
- Finding Equilibrium  63
- Dysfunctions  65
- Summary  65
- Exercises  68

**8. Projecting into the Future**  69
- Generating Projections  69
- Comparing Projections  69
- Summary  72
- Exercise  74

**9. Analysis and Symbolic Computation**  79
- Difference Equations  79
- Differential Equations  79
- Analysis and Simulation  80
- Analysis with WolframAlpha  82
- Analysis with SymPy  83
  - Differential Equations in SymPy  83
  - Solving the Quadratic Growth Model  84
- Summary  86
- Exercises  87

**10. Case Studies Part I**  89
- Historical World Population  89
- One Queue or Two?  89
- Predicting Salmon Populations  90
- Tree Growth  91

**PART II: FIRST-ORDER SYSTEMS**

**11. Epidemiology and SIR Models**  95
- The Freshman Plague  95
- The Kermack-McKendrick Model  96
- The KM Equations  97
- Implementing the KM Model  98
- The Update Function  99
- Running the Simulation  100
- Collecting the Results  101
- Now with a TimeFrame  103
- Summary  104
- Exercise  104

**12. Quantifying Interventions**  105
- The Effects of Immunization  105
- Choosing Metrics  107
- Sweeping Immunization  108
- Summary  110
- Exercise  110

**13. Sweeping Parameters**  111
- Sweeping Beta  111
- Sweeping Gamma  113
- Using a SweepFrame  114
- Summary  117
- Exercise  118

**14. Nondimensionalization**  119
- Beta and Gamma  119
- Exploring the Results  120
- Contact Number  122
- Comparing Analysis and Simulation  123
- Estimating the Contact Number  124
- Summary  125
- Exercises  125
- Under the Hood  126

**15. Thermal Systems**  127
- The Coffee Cooling Problem  127
- Temperature and Heat  128
- Heat Transfer  129
- Newton's Law of Cooling  129
- Implementing Newtonian Cooling  130
- Finding Roots  134
- Estimating r  135
- Summary  136
- Exercises  136

**16. Solving the Coffee Problem**  137
- Mixing Liquids  138
- Mix First or Last?  139
- Optimal Timing  140
- The Analytic Solution  141
- Summary  143
- Exercises  143

**17. Modeling Blood Sugar**  145
- The Minimal Model  146
- The Glucose Minimal Model  146
- Getting the Data  148
- Interpolation  149
- Summary  150
- Exercises  151

**18. Implementing the Minimal Model**  153
- Implementing the Model  154
- The Update Function  154
- Running the Simulation  156
- Solving Differential Equations  158
- Summary  162
- Exercise  162

**19. Case Studies Part II**  163
- Revisiting the Minimal Model  163
- The Insulin Minimal Model  164
- Low-Pass Filter  164
- Thermal Behavior of a Wall  166
- HIV  167

**PART III: SECOND-ORDER SYSTEMS**

**20. The Falling Penny Revisited**  171
- Newton's Second Law of Motion  171
- Dropping Pennies  172
- Event Functions  175
- Summary  176
- Exercise  176

**21. Drag**  177
- Calculating Drag Force  177
- The Params Object  179
- Simulating the Penny Drop  180
- Summary  183
- Exercises  183

**22. Two-Dimensional Motion**  185
- Assumptions and Decisions  185
- Vectors  186
- Simulating Baseball Flight  189
- Drag Force  191
- Adding an Event Function  192
- Visualizing Trajectories  194
- Animating the Baseball  196
- Summary  196
- Exercises  196

**23. Optimization**  199
- The Manny Ramirez Problem  200
- Finding the Range  201
- Summary  203
- Exercise  204
- Under the Hood  204

**24. Rotation**  205
- The Physics of Toilet Paper  206
- Setting Parameters  207
- Simulating the System  208
- Plotting the Results  210
- The Analytic Solution  212
- Summary  213
- Exercise  214

**25. Torque**  215
- Angular Acceleration  215
- Moment of Inertia  216
- Teapots and Turntables  216
- Two-Phase Simulation  219
  - Phase 1  220
  - Phase 2  220
  - Combining the Results  221
- Estimating Friction  223
- Animating the Turntable  225
- Summary  226
- Exercise  226

**26. Case Studies Part III**  227
- Bungee Jumping  227
- Bungee Dunk Revisited  228
- Orbiting the Sun  229
- Spider-Man  229
- Kittens  230
- Simulating a Yo-Yo  231
- Congratulations  233

**APPENDIX: UNDER THE HOOD**  235
- How run_solve_ivp Works  236
- How root_scalar Works  239
- How maximize_scalar Works  240

**Index**  243
