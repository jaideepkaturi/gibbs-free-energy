# 2. A small mathematical toolkit and a notation map

The research plots use probabilities, natural logarithms and derivatives. This chapter introduces what each does. You can return to it whenever a symbol seems unfamiliar.

## Fractions and probabilities

A probability is a number between zero and one. If mutually exclusive possibilities exhaust all outcomes, their probabilities add to one. For a randomly chosen occupied site, the chance of A is x and the chance of B is y. For a neighbor of a specified site, those probabilities need not be x and y: the identity of the central particle can matter.

A conditional probability means a probability given some information. C_(i|j) is the chance that a neighbor is species i when the central species is j. The vertical bar means given. The joint probability P_ij is the chance that a directed contact has neighbor i and center j. Multiplying the chance of center j by the conditional chance of its neighbor gives P_ij = x_j C_(i|j).

## Logarithms undo exponentials

The natural logarithm ln is the inverse of the exponential e raised to a power. If a = e^b, then ln a = b. A probability less than one has a negative logarithm. Consequently, −p ln p is positive when 0 < p < 1. This sign will be important for entropy.

Equation T2

$$
\ln(ab)=\ln a+\ln b,\quad \ln(a^n)=n\ln a,\quad \ln(e^a)=a
$$

$$
\ln(1)=0,\quad \ln(1/2)=-\ln2=-0.6931471806
$$

The logarithm converts products into sums. That makes it useful for counting arrangements: factorials and products of probabilities become sums after taking ln. At p = 0 the expression p ln p is defined by its limit, which is zero. We do not evaluate ln 0 directly.

## Ratios compare contact energy with thermal energy

R is the gas constant, 8.31446261815324 J mol⁻¹ K⁻¹. The symbol ε is the positive energy per mole of unlike contacts. Multiplying R by T gives a molar thermal-energy scale; r compares that scale with ε. The inverse ratio is b. The Boltzmann factor w is a relative weight for an unlike contact in the specified contact construction.

Equation T3

$$
RT=(8.31446261815324\ {\rm J\ mol^{-1}K^{-1}})T
$$

$$
r=\frac{RT}{\epsilon},\qquad w=e^{-\epsilon/(RT)}=e^{-1/r}
$$

$$
T=100\ {\rm K}:\quad r=1,\quad w=e^{-1}=0.3678794412
$$

At r = 1, w is approximately 0.368. This is a weight before probability normalization. It does not say that 36.8 percent of all bonds are unlike. Actual contact fractions also depend on composition and on the contact rule.

## The research notation, all in one place

Equation E1

$$
x_A=x,\quad x_B=y=1-x,\qquad P_{ij}=x_j C_{i\mid j}
$$

$$
r=\frac{RT}{\epsilon},\quad b=\frac{1}{r},\quad w=e^{-1/r},\quad F=\frac{g}{\epsilon}
$$

$$
L=x\ln x+y\ln y,\quad B=\sum_{ij}P_{ij}\ln P_{ij},\quad J=\sum_{ij}P_{ij}\ln C_{i\mid j}=B-L
$$

Read this group slowly. F is the dimensionless free energy g/ε. L is a sum over single-site fractions. B is a sum over the four joint contact probabilities. J is a sum over conditional probabilities, weighted by the corresponding joint probabilities. The indices i and j each run over A and B. The symbol Σ means add the four terms. We derive the identity J = B − L in Chapter 5.

| Symbol | Meaning and units |
| x, y | A and B mole fractions; dimensionless; y = 1 − x |
| x̄ | Overall A fraction of a possibly phase-separated sample |
| a, b | A fractions of the two coexisting phases; b in this use is an endpoint |
| b = 1/r | Inverse reduced temperature; distinguish from endpoint b by context |
| z | Number of neighbors assigned to each site; dimensionless |
| ε | Unlike-contact energy; J per mole of contacts |
| r, w | Reduced temperature RT/ε and contact weight exp(−1/r) |
| P_ij | Joint directed-contact probability; neighbor index first |
| C_(i|j) | Neighbor probability conditional on central species j |
| q | Each reciprocal unlike-directed-contact probability |
| g, h, s | Mixing free energy, enthalpy and entropy per mole of sites |
| F, H | g/ε and h_form/ε; dimensionless |
| L, B, J | Explicit logarithmic sums; dimensionless |
| σ | Slope of a coexistence supporting line for F; not entropy |
| u | Natural-logit composition coordinate |
| t | Temperature measured relative to a specified critical temperature |

Two notation collisions come from preserving the Eric report. The letter R is both the gas constant in equations and the reciprocal-contact label in model names. The letter b is both inverse reduced temperature and, in coexistence formulas, the right endpoint. In each derivation we say which use applies. N_A counts A particles; N_Av denotes the Avogadro constant.

## A derivative is a slope

The derivative g_x measures how fast g changes when composition changes slightly, at fixed temperature and other parameters. A second derivative g_xx measures how that slope changes: it describes curvature. A partial derivative means change one independent variable while holding the others fixed. Thus F_r changes r while holding x fixed.

Equation T4

$$
g_x=\lim_{d\to0}\frac{g(x+d)-g(x)}{d},\qquad F_r=\left(\frac{\partial F}{\partial r}\right)_x
$$

$$
\frac{d}{dx}(x\ln x)=\ln x+1,\qquad\frac{d}{dx}(y\ln y)=-(\ln y+1)
$$

$$
L_x=\ln\frac{x}{y},\qquad L_{xx}=\frac{1}{x}+\frac{1}{y}=\frac{1}{xy}
$$

The last two lines show how to differentiate the ideal entropy expression. Because y = 1 − x, changing x also changes y with the opposite sign. The chain rule accounts for this. We will introduce the chain rule for temperature explicitly in Chapter 13 rather than assuming familiarity with it now.

> Try it. Why is L_x zero at x = 1/2? Since x/y = 1 there, ln(x/y) = 0. Equal composition is a symmetry point, but symmetry alone does not tell us whether it is a minimum or a maximum of free energy.

## A slope example without thermodynamics

Consider the simple function f(x) = x² as a mathematical practice example. At x = 0.5 its value is 0.25. Increasing x by 0.01 gives 0.2601, so the change divided by 0.01 is 1.01. Using a step of 0.001 gives 1.001. As the step tends to zero, these estimates approach a slope of one. Differentiation extracts that limiting slope without repeatedly making the step smaller.

The derivative of x² is 2x, so the exact slope at 0.5 is one. The second derivative is two, meaning the slope increases as x increases and the curve bends upward. In a free-energy calculation, upward curvature resists small composition fluctuations. Downward curvature permits nearby phase combinations to lower the energy; Chapter 8 derives that connection rather than relying on a visual analogy.

A partial derivative uses the same limiting idea but states what stays fixed. F_x changes composition at fixed r, while F_r changes reduced temperature at fixed composition. These are different experiments on the same two-variable function. Keeping the constraints visible prevents a common mistake: differentiating a path that changes both variables when only one was meant to change.
