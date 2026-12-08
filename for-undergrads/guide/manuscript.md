# From mixing to phase diagrams

> Prepared for learning and independent exploration. Equation set WM-1; 7 December 2026. The model definitions and data match the Eric-facing research paper. The guide introduces the probability, logarithms and calculus used to interpret them. It distinguishes explicit model choices from mathematical consequences.

Begin with Chapters 1–3 for the physical question, notation and energy counting. Chapters 4–9 build contacts, entropy, free energy and phase stability. Chapters 10–12 compare composition and temperature coordinates. Chapters 13–19 interpret thermodynamic components and detailed phase topology. Chapters 20–22 provide the advanced numerical bridge; Chapters 23–24 supply experiments, exercises, worked answers and a glossary.

Use the first pass to understand the physical argument and the figures. On a second pass, reproduce the worked algebra with a calculator or spreadsheet. The advanced derivative and numerical sections are included for completeness; they are not prerequisites for understanding mixing or reading the first phase diagram.

Labels E1–E30 reproduce the equation groups of the Eric report without alteration. Labels T1 onward add teaching derivations. Research Figures 1–14 are the original plots and retain their original numbers. Schematics S1–S8 are additional explanations. The report deliberately uses the same symbols, including b for both inverse reduced temperature and a right coexistence endpoint; context is stated whenever the distinction matters.

The offline explorer opens from widgets/index.html. It allows you to vary temperature, the interaction energy and coordination, compare selected models, and export curves. Use it to test predictions after forming them on paper. The precision research CSVs contain refined endpoints, while the explorer estimates boundaries on a coarser grid.

# 1. Start with a mixture: what are we trying to predict?

Imagine a container holding two kinds of molecule, called A and B. They occupy equal amounts of space in this model. The container could contain one uniform mixture, or it could separate into regions with different compositions. Our question is: at a specified temperature and overall composition, which arrangement of material has the lowest free energy?

You do not need to know statistical mechanics to begin. You need the idea that energy can favor some arrangements, while the number of possible arrangements can favor others. Temperature controls the relative importance of those two influences. Later chapters introduce the mathematical tools that turn this idea into quantitative predictions.

## Composition describes amounts, not a picture

If there are N_A particles of A and N_B particles of B, the total number is N. The fraction of A is x. The fraction of B is y = 1 − x. A fraction of 0.4 means 40 percent A. It does not mean that every tiny region must contain exactly 40 percent A: local neighborhoods can fluctuate, and two equilibrium phases can have different compositions.

Equation T1

$$
g=h-Ts,\qquad \Delta g=\Delta h-T\Delta s\quad(T\ {\rm fixed})
$$

$$
x=\frac{N_A}{N_A+N_B},\qquad y=1-x,\qquad N=N_A+N_B
$$

The first line introduces g, h and s; we explain them below. In the second line, N_A and N_B count particles. The labels A and B could be exchanged without changing any physical assumption in this symmetric model.

![Schematic S1: Composition counts particles; arrangement counts possibilities](../schematics/S01_composition.png)

Schematic S1. Both sketches contain exactly 8 blue A sites and 12 orange B sites. Each has x = 8/20 = 0.4. Changing the arrangement changes contacts without changing the bulk composition. These are illustrative site drawings, not simulated configurations.

A homogeneous state has one macroscopic composition throughout the container. A two-phase state has two macroscopic regions: one at composition a, another at composition b. The entire sample still has a single overall composition, written x̄. We will use x for a composition at which a homogeneous curve is evaluated and x̄ when emphasizing the composition of the whole sample.

## The competition g = h − Ts

Here g is the molar mixing free energy, h is the molar mixing enthalpy, and s is the molar mixing entropy. The word mixing matters. Pure A and pure B define the zero reference. Negative g means the specified state is below that reference, not that the material has negative absolute energy.

Enthalpy h measures the energy cost in the pressure-independent, incompressible model used here. Unlike A–B contacts cost energy; like contacts are assigned zero contact energy. The model therefore tends to reduce unlike neighbors. Entropy s measures how many microscopic arrangements are represented by a macroscopic description. Many arrangements can favor mixing even when unlike contacts cost energy.

At fixed temperature T, the equilibrium state minimizes g while obeying conservation of A and B. Increasing T gives the entropy term a larger weight. This is a competition between model terms, not a guarantee that every possible model must have a simple one-gap phase diagram.

## Units are part of the model

Temperature is in kelvin. The lower-case quantities g and h are measured in joules per mole of sites, and s in joules per mole of sites per kelvin. A mole of sites means an Avogadro number of occupied positions. Multiplying T by s gives the same units as h, which makes h − Ts meaningful.

> Check your understanding. A sample has 8 A particles and 12 B particles. What are x and y? Can rearranging those particles change x? Answer: x = 0.4 and y = 0.6. Rearrangement leaves both fractions unchanged, although it can change the neighbors and the energy.

## How this guide matches the research report

The model definitions, numerical data, 14 research figures and notation match the Eric report. Research figures keep their numbers 1–14. Their equations carry labels E1–E30, with E meaning the corresponding equation group in the Eric report. Additional teaching steps carry labels T1, T2 and so on. Schematics S1–S8 are teaching aids; when a schematic contains an actual calculation, its model and parameters are stated.

The guide develops the selected five free-energy functions. It does not assume they are a unique description of every binary mixture. In particular, the independently normalized contact rule and the conditional-neighbor entropy have specific mathematical meanings that we will state explicitly before using them.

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

# 3. From particles to contacts: where the energy comes from

We replace a detailed liquid structure by a simple set of occupied sites. Every site has z neighbors. This is a modeling description of local contacts, not a claim that the molecules are frozen in place. Equal molecular sizes and complete occupancy remove volume and size differences from the comparison.

## Why the factor z/2 appears

Suppose N sites each list their z neighbors. That produces Nz entries. But each physical bond appears twice: once when its first endpoint is the center and once when its second endpoint is the center. The number of undirected bonds is therefore Nz/2.

![Schematic S2: Why contact energy contains z/2](../schematics/S02_bond_counting.png)

Schematic S2. Counting z neighbors from each of N sites gives Nz directed contact observations. Every undirected physical bond is encountered twice, so there are Nz/2 bonds. The local cartoon uses four drawn neighbors only for visibility; it does not change the calculation parameter z = 6.

The total unlike-directed-contact fraction is P_AB + P_BA. Multiplying the number of bonds per site, z/2, by that fraction and by the molar energy ε gives the inserted contact-energy term. We call it h_form because it is the energy formula used to construct the potential. Later we will compare it with the thermodynamic enthalpy obtained by differentiating that potential.

Equation T5

$$
N_{\rm bonds}=\frac{Nz}{2},\qquad h_{\rm form}=\frac{z\epsilon}{2}(P_{AB}+P_{BA})
$$

$$
P^{\rm MF}_{AB}=P^{\rm MF}_{BA}=xy,\qquad h_{\rm MF}=z\epsilon xy
$$

In mean field, the neighbor identity is independent of the center. The chance of center B and neighbor A is yx, and the reversed event is xy. Inserting both gives h_MF = zεxy. This factor is easily miscounted: the two oriented unlike events and the division by two both matter.

## The common calibration

Equation E2

$$
z=6,\quad \frac{\epsilon}{R}=100\ {\rm K},\quad \epsilon=831.446261815324\ {\rm J\ mol^{-1}}
$$

$$
\Omega=z\epsilon,\qquad T_{c,{\rm MF}}=\frac{z\epsilon}{2R}=300\ {\rm K}
$$

The default z = 6 is an illustrative coordination choice. The positive ε/R = 100 K means ε = 831.446261815324 J per mole of contacts. With these parameters, the mean-field upper critical temperature is 300 K; Chapter 9 derives that result. The symbol Ω = zε is the total mean-field interaction coefficient, not the single-contact energy.

All five models use this same ε and z in the initial comparison. A difference between their curves therefore cannot be attributed to fitting each model with a different energy scale. The later energy scan deliberately changes ε while keeping the other definitions fixed.

## A numerical energy check

At x = 1/2, random contacts give xy = 1/4. Thus h_MF = 6 × ε/4 = 1.5ε, or 1247.1693927 J/mol of sites. The chance that an oriented contact is unlike is 2xy = 1/2. Multiplying that probability by three bonds per site gives the same result.

At x = 0 or 1 there are no unlike contacts, so the mixing contact energy is zero. The function xy is symmetric under exchange of A and B and reaches its maximum at x = 1/2. Thus this contact-energy term alone favors pure endpoints. Entropy supplies the competing tendency toward mixing.

> Checkpoint. If z doubles at fixed x and ε in the MF contact-energy expression, h_MF doubles. If ε doubles, h_MF also doubles. This simple statement concerns the energy formula; changing z can have more complicated consequences once phase equilibrium and temperature-dependent local contacts are involved.

# 4. Building the contact probabilities: research Figure 1

Mean field ignores local preference. An energetic penalty for unlike neighbors suggests that unlike contacts should be less common than random mixing would predict. The two local-contact constructions in the report implement that idea differently. We will build each without changing the bulk composition.

## Read a matrix before reading the curves

Draw a two-by-two table. Its columns specify the central species, A then B. Its rows specify the neighboring species, A then B. The upper-right entry P_AB means neighbor A around center B. It does not mean center A with neighbor B.

Equation T6

$$
C_{A\mid A}+C_{B\mid A}=1,\quad C_{A\mid B}+C_{B\mid B}=1
$$

$$
P_{AA}+P_{BA}=x,\quad P_{AB}+P_{BB}=y
$$

$$
P_{AA}+P_{AB}=x\quad{\rm (bulk\ neighbor\ balance)}
$$

The column sums are fixed because we choose centers from the bulk mixture. A physically reciprocal directed-bond population must also have the correct row sums and equal off-diagonal entries: every A–B bond can be traversed in either direction. These are distinct tests, not three ways of saying the same thing.

![Schematic S3: Read the contact matrix by columns and rows](../schematics/S03_probability_matrix.png)

Schematic S3. Numeric contact probabilities at x = 0.2 and r = 1. Columns are central A/B and rows are neighboring A/B, exactly as in the report. Both matrices have column sums (0.2, 0.8). Only R also has the required row sums (0.2, 0.8) and equal off-diagonal entries.

The schematic evaluates the actual model formulas at x = 0.2 and r = 1. Notice that fixing both column sums does not automatically fix the row sums. That observation is the key distinction between the two closures.

## R: impose reciprocal contacts

If both unlike entries equal q, the column sums determine the remaining entries. The specified symmetric Boltzmann odds rule then sets q. This odds rule is a defining assumption of the contact closure; we do not derive it by minimizing each of the five later free energies.

Equation E3

$$
P_{AA}=x-q,\quad P_{AB}=P_{BA}=q,\quad P_{BB}=y-q
$$

$$
\frac{q^2}{(x-q)(y-q)}=e^{-2/r},\qquad 0\leq q\leq\min(x,y)
$$

$$
K=e^{2/r},\quad D=\sqrt{1+4(K-1)xy},\qquad q=\frac{2xy}{1+D}
$$

To solve it, multiply through by the denominator and introduce K = w⁻². Since x + y = 1, the resulting equation is only quadratic in q:

Equation T7

$$
q^2=w^2(x-q)(y-q)=w^2(xy-q+q^2)
$$

$$
(K-1)q^2+q-xy=0,\qquad K=w^{-2}
$$

$$
q=\frac{-1+\sqrt{1+4(K-1)xy}}{2(K-1)}=\frac{2xy}{1+D}
$$

$$
r\to\infty:\quad w\to1,\quad K\to1,\quad q\to xy
$$

The nonnegative root is selected because probabilities cannot be negative. The rationalized expression 2xy/(1 + D) avoids subtracting nearly equal numbers when the interaction becomes weak. At very high temperature, the weight approaches one and q approaches xy, recovering random contacts. That is a useful physical and numerical check.

## U: normalize each center separately

For a central A, the raw neighbor weights are x for A and yw for B. Divide each by their sum x + yw. For a central B, the corresponding weights are xw and y. Divide by y + xw. This constructs four conditional probabilities, each column summing to one.

Equation E4

$$
C^U_{A\mid A}=\frac{x}{x+yw},\qquad C^U_{B\mid A}=\frac{yw}{x+yw}
$$

$$
C^U_{A\mid B}=\frac{xw}{y+xw},\qquad C^U_{B\mid B}=\frac{y}{y+xw},\qquad P^U_{ij}=x_j C^U_{i\mid j}
$$

Multiplying each conditional column by its central fraction gives P^U. The separate normalizations generally do not produce the reciprocal bond population required by the other marginal. U is the explicitly specified independently normalized two-fluid local-fraction model. It is distinct from the conventional NRTL excess-Gibbs parameterization; no additional NRTL parameter is assumed here.

Equation E5

$$
\sum_i C_{i\mid j}=1,\qquad \sum_j x_j C_{i\mid j}=x_i,\qquad P_{ij}=P_{ji}
$$

The three equations above summarize normalization, neighbor balance and reciprocity. R satisfies all three. U satisfies the first and the central marginal by construction, but generally fails the other two away from x = 1/2. This limitation belongs to the specified construction; it is not an arithmetic mistake to fix by silently changing the formulas.

![Research Figure 1: Contact balance and dilute conditional behavior](../figures/01_contact_balance_and_dilute_limits.png)

Research Figure 1. R closure satisfies reciprocity and both marginals. U normalization fixes center fractions but generally violates neighbor balance and reciprocity. P_AB/x is a diagnostic ratio; for R only it equals C_B|A because reciprocity holds.

## How to read Figure 1

First compare the contact populations and the reciprocity/balance diagnostics. A residual is a quantity that should be zero if a condition holds. A visibly nonzero U residual means its independently normalized local neighborhoods do not constitute the same reciprocal population as R.

Next inspect the dilute conditional ratios. Conditional probabilities divide by the probability of the specified center. For example C_(B|A) = P_BA/x. The ratio P_AB/x gives the same number only if P_AB = P_BA. Confusing the indices can hide precisely the effect the figure tests.

At equimolar composition both rules agree:

Equation T8

$$
x=y=\frac{1}{2}:\quad q=\frac{w}{2(1+w)},\quad C_{B\mid A}=C_{A\mid B}=\frac{w}{1+w}
$$

$$
r=1:\quad q=0.1344707107,\quad C_{B\mid A}=0.2689414214
$$

> Worked check. At r = 1, q ≈ 0.134471 and C_(B|A) ≈ 0.268941. The reciprocal unlike fraction is 2q ≈ 0.268941, below the random equimolar value 0.5. Both statements are compatible because one concerns joint oriented probabilities and the other a conditional or total unlike fraction at this special composition.

# 5. Entropy: counting arrangements and information about neighbors

The energy term tells us which contacts are expensive. Entropy tells us how many arrangements are compatible with a description of the mixture. We begin with ideal-site mixing and then explain the conditional-neighbor entropy used by the C models.

## Count arrangements on distinguishable sites

Imagine ten labeled positions. Choose which five hold A; the other five hold B. There are 252 choices. If instead only one position holds A, there are ten choices. If all positions hold A, there is only one choice. Equal composition allows many more arrangements.

The factorial N! means multiply the positive integers from 1 through N. The number of ways to choose N_A of N sites is W = N!/(N_A!N_B!). Entropy is proportional to ln W. We distinguish the total sample entropy S_total from the lower-case molar entropy s.

Equation T9

$$
W=\frac{N!}{N_A!N_B!},\qquad S_{\rm total}=k_B\ln W,\qquad R=N_{\rm Av}k_B
$$

$$
\ln(N!)\simeq N\ln N-N
$$

$$
\ln W\simeq-N[x\ln x+y\ln y]=-NL
$$

$$
s_S=\frac{S_{\rm total}}{N/N_{\rm Av}}=-RL
$$

For enormous N, Stirling’s approximation replaces ln(N!) by N ln N − N. Substitute N_A = Nx and N_B = Ny, expand the logarithms, and the terms involving ln N cancel. This gives ln W ≈ −N(x ln x + y ln y). Dividing the total entropy by the number of moles N/N_Av converts k_B to R and gives s_S = −RL.

![Schematic S4: Why mixing entropy is largest near equal composition](../schematics/S04_entropy_counting.png)

Schematic S4. The left curve is the macroscopic ideal-site formula. The right panel counts exactly how many arrangements ten distinguishable sites have at each composition. It peaks at five A and five B. The finite-site count illustrates the origin of the entropy curve; Stirling’s approximation gives the molar expression in the large-system limit.

At x = 1/2, s_S = R ln 2 ≈ 5.7631463 J mol⁻¹ K⁻¹. At a pure endpoint, s_S = 0 under the mixing reference. The ideal-site expression depends on the bulk composition only. It does not ask whether particular neighboring species are correlated.

## Conditional entropy asks a different question

Suppose we know the species of the central site. How much uncertainty remains about its neighbor? For each center j, compute −Σ_i C_(i|j) ln C_(i|j). Average those values over centers with weights x_j. The result, multiplied by R, is the conditional-neighbor entropy used here.

Equation E6

$$
h_{\rm form}=\frac{z\epsilon}{2}(P_{AB}+P_{BA}),\qquad g=h_{\rm form}-Ts_{\rm form}
$$

$$
s_S=-RL,\qquad s_C=-RJ
$$

The first line states how the inserted contact energy and entropy reconstruct g. The second line states the two entropy choices. Each C model uses one conditional-neighbor entropy per site, with no extra factor z and no additional ideal-site entropy added on top. A different counting choice would define a different potential.

For example, if every A center must have an A neighbor and every B center a B neighbor, the neighbor is completely predictable once the center is known. The conditional entropy is then zero, even if x = y = 1/2. Conversely, for independent neighbors, C_(i|j) = x_i and the conditional expression reduces to the ideal-site value.

## Derive J = B − L

Use P_ij = x_j C_(i|j), take a logarithm, and multiply by P_ij. Summing the four terms separates the central-species contribution from the conditional contribution:

Equation T10

$$
\ln P_{ij}=\ln x_j+\ln C_{i\mid j}
$$

$$
B=\sum_j x_j\ln x_j\sum_i C_{i\mid j}+\sum_{ij}P_{ij}\ln C_{i\mid j}=L+J
$$

$$
I_R=\sum_{ij}P^R_{ij}\ln\frac{P^R_{ij}}{x_ix_j}=B_R-2L
$$

$$
s_C^R=s_S-RI_R\leq s_S
$$

The first two lines derive B = L + J using the central marginal only. That identity holds for both R and U. The final two lines introduce I_R, the mutual information for the reciprocal population. It measures how much knowing the central species helps predict the neighbor. For R, both marginals equal the bulk fractions, so I_R = B_R − 2L and the conditional entropy cannot exceed the ideal-site entropy.

For U, the neighbor marginal is generally not x_i. The expression B − 2L is therefore not the mutual information of its actual two marginals. Do not carry the reciprocal interpretation across merely because J = B − L still holds. The conditional entropy itself remains defined by its explicit sum.

> Common confusion. Entropy is not simply visual disorder, and conditional entropy is not total entropy of every bond in the sample. Here S and C name two precise mathematical choices in the free-energy functions. Their thermodynamic consequences must be tested after the functions are constructed.

# 6. Assemble the five free energies: research Figure 2

We now have two ingredients: a contact-energy term and an entropy expression. Combining them produces five scalar functions of composition and temperature. A scalar function assigns one number to each homogeneous state. All equilibrium predictions in the report follow from comparing these numbers under conservation of material.

## Decode the model names

MF is mean field: random contacts with ideal-site entropy. R means reciprocal contacts, U means independently normalized local fractions, S means the single-site entropy −RL, and C means the conditional-neighbor entropy −RJ. The same letter R appearing by itself in a formula is the gas constant.

Equation E7

$$
F_{\rm MF}=zxy+rL
$$

$$
F_{\rm R-S}=zq+rL,\qquad F_{\rm R-C}=zq+rJ_R
$$

$$
F_{\rm U-S}=\frac{z}{2}(P^U_{AB}+P^U_{BA})+rL
$$

$$
F_{\rm U-C}=\frac{z}{2}(P^U_{AB}+P^U_{BA})+rJ_U
$$

Read each line as contact cost plus the dimensionless entropy contribution. Because L and J are negative or zero, the entropy contribution rL or rJ usually lowers F. The sign agrees with g = h − Ts. For reciprocal contacts, P_AB + P_BA = 2q, so the inserted energy is zεq.

| Model | Contact probabilities | Entropy inserted in the potential |
| MF | Independent random contacts x_i x_j | Ideal-site s_S |
| R-S | Reciprocal closure q(x,r) | Ideal-site s_S |
| R-C | Reciprocal closure q(x,r) | Conditional-neighbor s_C |
| U-S | Independently normalized C^U | Ideal-site s_S |
| U-C | Independently normalized C^U | Conditional-neighbor s_C |

The model is fully specified only when both columns are fixed. A contact rule alone does not determine the entire potential. Nor does the label C imply that thermodynamic consistency has already been established; Chapter 14 evaluates that issue directly.

## Work through one mean-field point

At equal composition the energy and entropy have particularly simple values:

Equation T11

$$
x=y=1/2:\quad h_{\rm MF}=\frac{z\epsilon}{4},\quad s_{\rm MF}=R\ln2
$$

$$
\frac{g_{\rm MF}}{\epsilon}=\frac{z}{4}-r\ln2
$$

$$
T=100\ {\rm K}:\quad F_{\rm MF}=1.5-\ln2=0.8068528194
$$

At T = 100 K, r = 1, so F_MF ≈ 0.806853. Multiply by ε to get g in J/mol of sites. At 300 K the same composition has r = 3 and F_MF = 1.5 − 3 ln 2, which is negative. Temperature has increased the magnitude of the favorable entropy contribution without changing the mean-field contact energy at that composition.

This calculation concerns the homogeneous state at x = 1/2. Even if its free energy is positive relative to pure endpoints, the actual equilibrium comparison still requires all possible phase combinations. Conversely, negative g does not by itself guarantee that a homogeneous state is stable against splitting into two mixed phases.

## Read the homogeneous curves first

> Reading task. On the 250 K panel, identify the MF curve and its equilibrium segment. Then compare it with the local-composition models. At this temperature MF is below its upper critical point, while the other four models are above theirs. The appearance of straight equilibrium segments follows that distinction.

![Research Figure 2: Homogeneous free energy and equilibrium convex envelopes](../figures/02_free_energy_and_convex_envelopes.png)

Research Figure 2. Solid: homogeneous g. Dashed: sampled globally convexified equilibrium g. Low-temperature censored gaps use the truncated numerical domain and are flagged in CSV. All functions share zero pure-component reference.

Figure 2 shows six temperatures with identical pure-component references. Start at 330 K, above every upper critical temperature in this comparison. Then move toward lower temperature and look for bends, multiple wells and straight equilibrium segments.

Solid lines give g for a uniform sample at the horizontal-axis composition. Dashed lines give the lower convex envelope: the lowest free energy accessible by allowing the material to split while keeping the same overall composition. A dashed straight segment joins two coexistence compositions. It is not an interpolation error or a third homogeneous free-energy model.

# 7. Why a straight line can beat a homogeneous mixture

Suppose a sample can divide into two regions at compositions a and b. Let λ be the fraction of sites, or equivalently the fraction of moles of sites, in the phase at a. The other fraction is 1 − λ. We neglect the interfacial free energy per mole in the macroscopic limit; the calculation predicts bulk phase equilibrium, not droplet size or nucleation barriers.

## Conservation gives the lever rule

Count the A in both phases. The phase at a contributes λa to the overall A fraction, and the phase at b contributes (1 − λ)b. Solving for λ gives:

Equation T12

$$
\bar x=\lambda a+(1-\lambda)b
$$

$$
\lambda=\frac{b-\bar x}{b-a},\qquad1-\lambda=\frac{\bar x-a}{b-a}
$$

$$
g_{\rm split}(\bar x)=\lambda g(a)+(1-\lambda)g(b)
$$

$$
a=0.1,\quad b=0.9,\quad\bar x=0.3:\quad\lambda=0.75
$$

The last line is a simple numerical example. With a = 0.1, b = 0.9 and overall x̄ = 0.3, three quarters of the material must be in the A-poor phase. Check: 0.75 × 0.1 + 0.25 × 0.9 = 0.3. These are illustrative endpoints, not a claim about a particular calculated temperature.

The free energy of the two-phase sample is the same weighted average of endpoint free energies. As x̄ moves between a and b, λ changes linearly. That is why the free energy of this family of two-phase samples is a straight line connecting the two endpoints on a g-versus-composition plot.

![Schematic S5: A straight line describes a physical two-phase mixture](../schematics/S05_common_tangent.png)

Schematic S5. An actual mean-field calculation at r = 2, z = 6. The coexisting compositions are a ≈ 0.070720 and b ≈ 0.929280. Between them, splitting into these endpoint compositions has lower free energy than the homogeneous curve. The overall fraction changes the amounts of the two phases, rather than their endpoint compositions.

## Which line is the equilibrium line?

Any two endpoints define a line and a physically admissible phase average between them. But equilibrium selects the lowest free energy at each conserved overall composition. The lower convex envelope is the bottom boundary of all such admissible homogeneous states and phase combinations.

For a smooth supporting line, its slope must match the free-energy slope at both contact points. If one slope differed, moving that endpoint slightly would produce a lower line. The equal-slope condition and the slope of a line through two points give the common-tangent equations:

Equation E8

$$
g_x(a)=g_x(b)=\frac{g(b)-g(a)}{b-a}
$$

$$
g(x)\geq g(a)+g_x(a)(x-a),\qquad 0\leq x\leq1
$$

The first line makes the tangent common. The second makes it globally supporting: the line cannot cut above g anywhere in the composition domain. Solving the equal-slope equations alone can produce a local or spurious tangent. The support inequality excludes those cases.

## Why “global” matters

A curve can have more than two wells. In that case the lower envelope may contain several straight segments separated by stable curved pieces. A symmetric model can have a gap on each side of x = 1/2, with a stable middle region. Symmetry mirrors such gaps; it does not force every gap to connect a with 1 − a.

This is why the numerical engine keeps all detected intervals. It first finds the lower convex hull of a sampled curve, then refines its candidate supporting endpoints. The figures do not impose one broad coexistence region in advance.

## A physical meaning for tangent intercepts

Chemical potential describes how the total free energy changes when a small amount of one component is added. It is the free-energy cost per mole for that addition, with the other amount, temperature and pressure held fixed. For mixing contributions, write total mixing free energy as G = n g(x), where n_A and n_B are amounts in moles, not particle counts.

Equation T13

$$
G=n g(x),\qquad n=n_A+n_B,\qquad x=n_A/n
$$

$$
\left(\frac{\partial x}{\partial n_A}\right)_{n_B}=\frac{1-x}{n},\qquad\left(\frac{\partial x}{\partial n_B}\right)_{n_A}=-\frac{x}{n}
$$

$$
\mu_A=\left(\frac{\partial G}{\partial n_A}\right)_{T,p,n_B},\qquad\mu_B=\left(\frac{\partial G}{\partial n_B}\right)_{T,p,n_A}
$$

Use the product rule on G and the two composition derivatives shown above. This gives the chemical-potential formulas in the report:

Equation E9

$$
\mu_A=g+(1-x)g_x,\qquad\mu_B=g-xg_x
$$

A tangent to g at x can be written as a line whose value at composition zero is μ_B and whose value at one is μ_A. A common tangent therefore gives equality of both chemical potentials in the two phases. Geometry and the condition of no free-energy gain from exchanging A or B are the same equilibrium statement.

> Checkpoint. Does the overall composition have to equal a coexistence endpoint? No. The endpoints describe the compositions inside the two phases. The overall composition sets their amounts through λ. Confusing composition with amount is one of the most common obstacles to reading a phase diagram.

# 8. Turning free-energy curves into a phase diagram: research Figure 3

A single g-versus-x curve answers an equilibrium question at one temperature. A phase diagram collects the coexistence endpoints over many temperatures. Put composition on the horizontal axis and temperature on the vertical axis; each dot marks one end of a supporting tie line.

![Research Figure 3: Global coexistence and local stability](../figures/03_phase_diagrams_linear.png)

Research Figure 3. Filled points: globally supported coexistence endpoints. Faint crosses: spinodals. Multiple gaps are retained. Censored and unrefined endpoints excluded; absence below the cutoff is not a claim of no coexistence.

To read Figure 3, choose a model color and draw an imaginary horizontal line at a fixed T. If it intersects a pair of binodal endpoints that belong to one gap, overall compositions between that pair separate into the endpoint phases. If there are several gaps, apply this statement to each gap separately. The intervening central region may remain homogeneous.

## Binodal and spinodal answer different questions

The binodal is the equilibrium coexistence boundary obtained from the global lower envelope. The spinodal marks loss of local stability to very small composition fluctuations. A state can resist small fluctuations while still having a higher free energy than some finite phase split. Such a state is metastable in this bulk thermodynamic description.

Imagine replacing a uniform composition x by equal amounts at x + d and x − d. This keeps the overall composition unchanged. A Taylor expansion, meaning a local approximation in powers of the small change d, gives:

Equation T14

$$
\frac{g(x+d)+g(x-d)}{2}=g(x)+\frac{1}{2}g_{xx}(x)d^2+O(d^4)
$$

$$
g_{xx}<0\ \Longrightarrow\ \frac{g(x+d)+g(x-d)}{2}<g(x)\quad(d\ {\rm small})
$$

The terms linear in d cancel because the fluctuations are equal and opposite. If g_xx is negative, the quadratic term lowers the free energy. Thus arbitrarily small composition separation is favorable. If g_xx is positive, small symmetric changes raise g, although a larger phase split may still lower it.

![Schematic S6: Local stability asks about nearby compositions](../schematics/S06_curvature.png)

Schematic S6. Actual MF curves at r = 2, z = 6. The shaded interval has F_xx < 0, between the spinodal roots x = 0.211325 and 0.788675. This is narrower than the full coexistence interval. Outside the spinodal, local convexity alone does not guarantee global equilibrium.

The schematic uses an actual MF calculation. Its orange spinodal interval is narrower than the coexistence interval in the common-tangent schematic. The space between spinodal and binodal is the useful picture of metastability. This construction says nothing about how fast a sample separates; dynamics requires additional information.

## Criticality requires more than zero curvature

Equation E10

$$
g_{xx}=0\quad {\rm (spinodal)}
$$

$$
g_{xx}=g_{xxx}=0,\quad g_{xxxx}>0\quad {\rm (ordinary\ critical)}
$$

A spinodal has g_xx = 0. At an ordinary critical point, the two nearby coexistence phases merge and the curvature and its first composition derivative vanish together: g_xx = g_xxx = 0. A positive fourth derivative gives the appropriate leading local stabilizing term. The branch must also be globally stable.

A center-curvature zero can fail that test if its fourth derivative is negative, or if some distant supporting line lies lower. This distinction becomes central to the reentrant diagrams later. Do not label every place a spinodal crosses x = 1/2 as a critical point.

## What Figure 3 already tells us

The MF upper critical temperature is 300 K. The local models have lower upper critical temperatures for the shared parameter choice. R-S and U-C end at mirrored off-center critical compositions. These results are possible even though all five potentials are symmetric under x ↔ 1 − x.

Symmetry guarantees a mirror image, not a unique central endpoint. A pair of off-center critical points is entirely compatible with a symmetric free energy. The topology of the supporting envelope determines whether those points belong to separate gaps.

> Practice. At 250 K, which model can have a two-phase interval? MF. Its upper critical temperature is 300 K; the other four upper critical temperatures are below 250 K. At 100 K, is every composition necessarily two-phase? No. Follow the relevant gap endpoints; a low temperature alone does not specify every composition’s state.

# 9. Solve the mean-field benchmark by hand

The mean-field model is simple enough to derive its main phase relations analytically. This gives a reliable reference before we trust more complicated numerical curves. We use the same derivative notation as the report and show where each equation comes from.

## First derivative: the slope of F

Start from F_MF = zxy + rL. At fixed r, the derivative of xy = x(1 − x) is 1 − 2x. Chapter 2 gave L_x = ln(x/y). Adding those derivatives gives F_x. Differentiate again using L_xx = 1/(xy) to obtain F_xx.

Equation E12

$$
F_{x,{\rm MF}}=z(1-2x)+r\ln\frac{x}{1-x},\qquad F_{xx,{\rm MF}}=-2z+\frac{r}{xy}
$$

$$
r_{c,{\rm MF}}=\frac{z}{2},\qquad r_{{\rm sp},{\rm MF}}=2zxy
$$

$$
r_{{\rm bin},{\rm MF}}=\frac{z(1-2x)}{\ln[(1-x)/x]}\quad (0<x<1/2)
$$

The spinodal is where F_xx = 0. Solving −2z + r/(xy) = 0 gives r_sp = 2zxy. Notice that multiplying F by positive ε changes the scale of derivatives but not where they are zero, so we can use F rather than g to locate these events.

## Symmetry simplifies the outer coexistence pair

For a symmetric outer pair a and 1 − a, F(a) = F(1 − a). The line connecting the endpoints is horizontal. Therefore F_x(a) = 0. Solving the first derivative equation for r gives the binodal formula in E12. This is a special simplification, not a rule for every gap in a symmetric model.

At x = 0.1, z(1 − 2x) = 4.8 and ln[(1 − x)/x] = ln 9. Thus r_bin = 4.8/ln 9 ≈ 2.18457414. With ε/R = 100 K, T_bin ≈ 218.457414 K. The spinodal at that same composition is r_sp = 12 × 0.09 = 1.08, or 108 K. Their difference illustrates that global coexistence and local instability occur at different temperatures for the same composition.

## Derive the critical temperature

By symmetry, the centered candidate has x = y = 1/2. Substitute xy = 1/4 into the curvature condition. Then verify the third- and fourth-derivative tests rather than stopping at zero curvature:

Equation T15

$$
F_{xx}(1/2)=-2z+4r,\qquad F_{xx}(1/2)=0\ \Longrightarrow\ r_c=z/2
$$

$$
F_{xxx}=r\left(-\frac{1}{x^2}+\frac{1}{y^2}\right),\qquad F_{xxxx}=2r\left(\frac{1}{x^3}+\frac{1}{y^3}\right)
$$

$$
F_{xxxx}(1/2)=32r>0\quad(r>0)
$$

$$
r=2,\ z=6:\quad x_{\rm sp}=\frac{1\pm\sqrt{1-4r/(2z)}}{2}=0.2113248654,\ 0.7886751346
$$

For z = 6, r_c = 3 and T_c = 300 K. The fourth derivative is positive at this point. The globally supported MF coexistence endpoints merge there, so it is an ordinary critical point. Below it the center curvature is negative; above it the MF curve is convex throughout the composition domain.

The final line gives the MF spinodal endpoints at r = 2, corresponding to 200 K. They are approximately 0.211325 and 0.788675. The coexistence endpoints at that temperature are farther apart, approximately 0.070720 and 0.929280, as shown in Schematic S5. The two pairs serve different purposes.

## An independent thermodynamic checkpoint

Equation E30

$$
x=0.1:\quad r_{{\rm bin},{\rm MF}}=\frac{4.8}{\ln9}=2.18457414390441,\quad r_{{\rm sp},{\rm MF}}=1.08
$$

$$
x=0.5,\ T=300\ {\rm K}:\quad g=-481.774503770208\ {\rm J\ mol^{-1}}
$$

$$
h=1247.169392722986\ {\rm J\ mol^{-1}},\quad s=5.763146321643979\ {\rm J\ mol^{-1}\ K^{-1}}
$$

The second and third lines give the homogeneous MF values at x = 1/2 and 300 K. Compute h − Ts with the numbers provided and you recover g ≈ −481.7745038 J/mol. Units matter: s is per kelvin, so multiply it by 300 K before subtracting.

This is a particularly useful check because no local-contact derivative is needed in MF: h_form has no temperature dependence at fixed composition and the ideal-site entropy depends on composition only. The formula components and thermodynamic derivatives coincide for this model. The later local-composition models require more care.

> Try it. Increase ε/R from 100 K to 200 K while keeping z = 6. What happens to the MF critical temperature? It becomes 600 K, since r_c stays equal to three. In Chapters 11–12 we show that the same type of scaling applies to every defined model, not only MF.

# 10. Seeing dilute mixtures: research Figure 4

A linear composition axis treats the interval from 0.4 to 0.5 as equally wide as the interval from 0 to 0.1. But the change from one A in a million sites to one A in a thousand sites is also scientifically meaningful, even though both points crowd near zero on that axis.

## Odds and the logit coordinate

The ratio x/(1 − x) compares the abundance of A with B. It is sometimes called the odds of A. Taking its natural logarithm defines u. The inverse relation converts u back into x:

Equation E11

$$
u=\ln\frac{x}{1-x},\qquad x=\frac{1}{1+e^{-u}},\qquad x\leftrightarrow1-x\ \Longleftrightarrow\ u\leftrightarrow-u
$$

At x = 1/2 the odds are one and u = 0. For A-poor mixtures u is negative; for A-rich mixtures it is positive. Exchanging A and B replaces the odds by their reciprocal and therefore changes the sign of u. This is why the logit plot keeps symmetry about its center.

![Schematic S8: Changing coordinates does not change the mixture](../schematics/S08_logit.png)

Schematic S8. The same seven compositions are shown on linear and natural-logit axes. Equal logit steps correspond to equal ratios of x/(1 − x). Exchanging A and B changes u to −u, so equimolar composition is at u = 0.

The schematic plots the same seven compositions twice. No model parameter changes. A change of coordinate changes spacing on the page, not the physical sample or its phase boundary.

![Research Figure 4: Dilute wings on the natural-logit axis](../figures/04_phase_diagrams_logit.png)

Research Figure 4. Same data and conventions as Figure 3. The composition domain is 10^-10 to 1−10^-10; all mirror compositions are explicitly exported.

## Read Figure 4 from the center outward

Near u = 0, inspect the central phase structure. Far to the left and right, inspect dilute wings that were compressed in Figure 3. The data are the same coexistence and spinodal records; the natural-logit axis makes another part of their geometry visible.

The phase calculation uses a finite interval, x from 10⁻¹⁰ to 1 − 10⁻¹⁰. Mathematically, the pure endpoints would be at infinite negative and positive logit, so they cannot be plotted at finite u. Missing very-low-temperature tails may reflect this cutoff rather than disappearance of coexistence.

## How derivatives transform

Changing coordinates also changes numerical slopes. Differentiate u = ln x − ln(1 − x). The two terms add, because differentiating the second logarithm brings an additional minus sign.

Equation T16

$$
\frac{du}{dx}=\frac{1}{x}+\frac{1}{1-x}=\frac{1}{x(1-x)},\qquad\frac{dx}{du}=x(1-x)
$$

$$
x=0.01:\ u=\ln(1/99)=-4.595119850,\qquad x=1/2:\ u=0
$$

A small physical composition change near a dilute endpoint can correspond to a substantial change in u. For that reason dT/dx and dT/du have different numerical magnitudes and units of coordinate change. Neither is more correct. They answer different plotting questions, and Figure 10 supplies both.

> Calculator check. x = 0.01 gives u ≈ −4.59512; x = 0.99 gives +4.59512. Equal logit increments approximately multiply dilute concentrations by a fixed factor.

# 11. Two ways to compare temperatures: research Figures 5 and 6

A model comparison can answer two different questions. What happens at the same physical interaction energy? And what differences remain after each model’s upper critical temperature is used as its own reference? The plots use separate axes to keep these questions distinct.

## Figure 5: hold the contact-energy scale fixed

The reduced temperature is r = RT/ε. In the default comparison, all models share ε/R = 100 K, so T = 100r K. Replacing T by r therefore just divides every vertical coordinate by 100. Relative shifts between models remain intact.

![Research Figure 5: Dimensionless temperature comparison](../figures/05_reduced_energy_temperature.png)

Research Figure 5. Common energy calibration ε/R=100 K makes T=100r K. Comparing at equal r holds the contact-energy scale fixed.

The mean-field maximum is r_c = 3. R-S ends much lower, at r_c ≈ 1.63743. Those values are not fitted independently: they follow from different functions F(x,r,z) with the same interaction parameter. The reduced-energy plot is therefore a fair common-energy comparison of those specified functions.

## Figure 6: let each model define its own critical scale

Suppose instead that we shift and divide temperature by each model’s highest ordinary critical temperature. The quantity t is zero at that model’s upper critical point and is negative below it.

Equation E13

$$
t=\frac{T-T_c}{T_c}=\frac{r-r_c}{r_c}
$$

This operation aligns the upper critical temperatures. It does not move critical compositions toward 1/2 or remove additional transition events. A curve that ends off center still ends off center. A model that has several coexistence intervals can retain those intervals after the temperature normalization.

![Research Figure 6: Comparison relative to each highest ordinary critical temperature](../figures/06_each_model_critical_scaling.png)

Research Figure 6. Tc uses the highest globally supported ordinary critical candidate. R-S and U-C have two mirrored off-center critical compositions, and other transitions; scaling does not remove topology differences.

The term upper matters because some models have other center thresholds and three-phase events at lower temperatures. T_c here always means the highest globally stable ordinary critical temperature used for the normalization, not any arbitrary root of a curvature equation.

| Model | Upper critical T and critical composition |
| MF | 300.000000 K at x = 0.500000 |
| R-S | 163.743082 K at x ≈ 0.297585 and 0.702415 |
| R-C | 200.000000 K at x = 0.500000 |
| U-S | 222.150935 K at x = 0.500000 |
| U-C | 200.058592 K at x ≈ 0.156606 and 0.843394 |

## A worked normalization

For MF at 250 K, t = (250 − 300)/300 = −1/6. For R-C at that same physical temperature, t = (250 − 200)/200 = 0.25. Equal physical temperature is therefore not equal distance from the two critical points.

Conversely, t = −0.5 means 150 K for MF but 100 K for R-C under the common ε calibration. Always state the temperature coordinate before comparing curves. Otherwise a shape difference and a scale difference can become confused.

> Reading question. R-C and U-C have upper critical temperatures differing by only about 0.059 K. Does Figure 6 make their phase diagrams identical? No. Their critical compositions and lower-temperature gap structure differ. Matching a single temperature cannot make two different free-energy functions equivalent.

# 12. Changing the contact energy: research Figure 7

The previous chapter changed temperature coordinates. We now deliberately change the physical energy parameter ε and ask how the diagram responds. For the specified model class, the answer follows exactly from dimensional reasoning.

## Identify every place ε appears

The physical free energy is ε multiplied by F. Inside F, temperature appears through r = RT/ε. There is no second energy scale and no temperature dependence of ε or z. Thus multiplying ε and T by the same positive factor leaves r unchanged and multiplies all free-energy values by that factor.

Equation T17

$$
g(x,T;\epsilon,z)=\epsilon F\!\left(x,\frac{RT}{\epsilon},z\right)
$$

$$
\epsilon\to c\epsilon,\quad T\to cT:\quad r\to r,\quad g\to cg
$$

$$
T_c=\frac{\epsilon}{R}r_c,\qquad \frac{T-T_c}{T_c}=\frac{r-r_c}{r_c}
$$

Multiplying the entire curve by a positive constant does not change which line lies below it, which compositions support a tangent, or where its curvature is zero. Consequently the coexistence compositions at a given r stay the same. Only the physical temperature associated with that r changes.

Equation E14

$$
T=\frac{\epsilon}{R}r,\qquad T(c\epsilon)=cT(\epsilon),\qquad t=\frac{T-T_c}{T_c}
$$

The final definition of t is the same model-specific normalization used with Figure 6. Here the important scaling statement is T(cε) = cT(ε) at the same reduced event or branch point.

![Research Figure 7: Changing the energy scale multiplies physical temperature](../figures/07_epsilon_temperature_scaling.png)

Research Figure 7. ε/R=50,100,200 K; all dimensionless parameters fixed. Marker sets show exact temperature-axis scaling. Right panel is their common dimensionless curve; this property follows from F(x,r) and is conditional on the chosen model form.

## Work an example before inspecting the collapse

For R-S, the upper critical temperature is approximately 163.743082 K when ε/R = 100 K. If ε/R becomes 50 K, it becomes approximately 81.871541 K. If ε/R becomes 200 K, it becomes approximately 327.486163 K. Its critical compositions do not change at fixed z and model definition.

The same factor applies to spinodals and three-phase temperatures. This is why Figure 7’s curves separate along the physical-temperature axis and coincide on the reduced axis. The collapse is an exact property of these formulas, rather than an approximate empirical discovery.

## Know the assumptions behind the result

The scaling requires a single temperature-independent energy scale and fixed z. If a new physical contribution introduced another independent energy scale or a temperature-dependent parameter, the argument would need to be revisited. Neither addition is part of the five functions studied here.

Changing z is also a different operation from changing ε. The energy terms contain z, but the contact weight w = exp(−1/r) does not contain z. Altering z can therefore change the shape of F as well as a critical temperature. Use the explorer to investigate this distinction after you understand the default curves.

> Prediction exercise. If ε is multiplied by 1.5, where does the MF upper critical temperature move? From 300 to 450 K. What happens to the R-S three-phase event near 48.0895 K? It moves to about 72.1343 K. What happens to its endpoint compositions at that corresponding event? They remain unchanged under the specified scaling.

# 13. What enthalpy and entropy does a free energy imply? Research Figure 8

Up to now, we have used free energy to decide which state is favored. We now ask a second question: what thermodynamic entropy and enthalpy follow from the very same function? This requires a derivative with respect to temperature.

## Why the slope of g versus T gives entropy

For a thermodynamic Gibbs free energy, the fundamental relation at fixed pressure and composition is g_T = −s. More generally a Gibbs differential contains entropy, volume and composition terms; here pressure and composition are held fixed, so only −s dT remains. This derivative relation is an additional thermodynamic statement, not merely an algebraic rearrangement of g = h − Ts with arbitrary temperature-dependent h and s.

Once g is supplied as the model potential, we define its thermodynamic entropy by that relation and then its thermodynamic enthalpy by h = g + Ts. This guarantees that the derivative-based quantities belong to the same potential used for phase equilibrium.

## Follow all temperature dependence

Recall g = εF and r = RT/ε. Since ε is held fixed, a change in T produces a change in r of R/ε times the temperature change. The chain rule multiplies these two rates:

Equation T18

$$
\frac{\partial r}{\partial T}=\frac{R}{\epsilon},\qquad g_T=\epsilon F_r\frac{R}{\epsilon}=RF_r
$$

$$
F=H+r\mathcal{J},\qquad F_r=H_r+\mathcal{J}+r\mathcal{J}_r
$$

$$
s=-R\mathcal{J}-RH_r-Rr\mathcal{J}_r
$$

The first line gives g_T = RF_r. The remaining lines start from F = H plus r times calligraphic J, where calligraphic J means L, J_R or J_U depending on the model. The product rule differentiates both r and the entropy function. The contact-energy function H can also change with temperature.

Equation E15

$$
s=-\left(\frac{\partial g}{\partial T}\right)_{x,\epsilon,z}=-RF_r
$$

$$
h=g+Ts=\epsilon(F-rF_r),\qquad g=h-Ts
$$

Read these three formulas as a sequence: differentiate F to find s, then combine g and Ts to find h, and finally check the reconstruction g = h − Ts. For local-composition models the derivative follows q(x,r) or C(x,r); it does not freeze the contacts.

![Schematic S7: A temperature derivative must follow the model](../schematics/S07_total_derivative.png)

Schematic S7. A dependency diagram, not a new physical model. Temperature changes both the explicit entropy multiplier and the local contacts. The derivative of g with respect to T includes both effects; freezing contacts computes a different derivative.

The dependency diagram is deliberately simple. Change T, recompute the contacts, and then recompute g. A finite difference that follows that path approximates the derivative needed here. Holding contacts fixed would answer a different mathematical question.

## Phase separation changes how components are averaged

For an overall composition in a two-phase gap, use the same endpoint amounts that conserve material. Apply the lever rule to each thermodynamic component:

Equation E16

$$
\lambda=\frac{b-\bar{x}}{b-a},\qquad A_{\rm eq}(\bar{x})=\lambda A(a)+(1-\lambda)A(b)
$$

$$
A\in\{g,h,s\}
$$

The letter A in the second line is a generic placeholder for one of g, h or s; it is not the chemical species A. The fraction λ is the amount of the phase at composition a, not the overall concentration x̄. Conservation determines λ from a, b and x̄.

At fixed temperature and endpoints, phase averages are straight lines as functions of the overall composition. They do not describe a uniform intermediate mixture; they describe different amounts of two endpoint phases.

![Research Figure 8: Thermodynamic components and lever-rule phase averages](../figures/08_thermodynamic_components.png)

Research Figure 8. h=g−Tg_T and s=−g_T include total contact response. Solid: homogeneous; dashed: lever-rule equilibrium on each gap. These quantities obey g=h−Ts by construction and may differ from the formula components.

## Read Figure 8 in two directions

Across each row, compare g, h and s at the same temperature. Check their units: the entropy panel is J mol⁻¹ K⁻¹, so its contribution to g must be multiplied by T. Between the rows, compare 100 K with 250 K and ask which models still have equilibrium phase-separated segments.

Solid curves give homogeneous thermodynamic values. Dashed curves give phase averages. For each corresponding triplet, g = h − Ts holds. Comparing a solid g with a dashed h would mix different physical states and would not be a valid identity check.

At an exact three-phase degeneracy, conserving total material alone does not uniquely determine all three amounts. The equilibrium g remains fixed, while h and s can depend on those amounts. The chosen component snapshots avoid those exact temperatures.

> Worked check. For homogeneous MF at 300 K and x = 1/2, h ≈ 1247.1694 J/mol and s ≈ 5.7631463 J mol⁻¹ K⁻¹. The entropy term is Ts ≈ 1728.9439 J/mol, giving g ≈ −481.7745 J/mol. A component can be positive while the free energy is negative.

# 14. Two decompositions of one free energy: research Figure 9

It is tempting to look at g = h_form − Ts_form and call the two inserted pieces the thermodynamic enthalpy and entropy. That is valid only if those pieces satisfy the temperature-derivative relation of the potential. Temperature-dependent contacts make this a real issue rather than a matter of labeling.

## Derive the difference instead of assuming cancellation

Let H = h_form/ε and let calligraphic J be the logarithmic function whose negative times R is s_form. The derivative from the preceding chapter is F_r = H_r plus calligraphic J plus r times its r derivative. Subtracting the inserted entropy from the thermodynamic entropy s = −RF_r gives:

Equation E17

$$
F=H+r\mathcal{J},\quad H=\frac{h_{\rm form}}{\epsilon},\quad s_{\rm form}=-R\mathcal{J}
$$

$$
\frac{s-s_{\rm form}}{R}=-H_r-r\mathcal{J}_r,\qquad h-h_{\rm form}=T(s-s_{\rm form})
$$

The first difference is −R times the contact-energy response and the extra entropy-function response. Multiplying it by T gives the enthalpy difference. Thus a discrepancy in the entropy panel has a compulsory matching discrepancy in the enthalpy panel.

Both decompositions reconstruct the same g algebraically. Only the derivative-based one is being called thermodynamic h and s in this resource. The data retain the inserted quantities with a form suffix and the derivative-based quantities with a thermo suffix, so you can inspect either without confusing them.

![Research Figure 9: Contact components and thermodynamic derivatives](../figures/09_formula_thermodynamic_consistency.png)

Research Figure 9. Nonzero discrepancies quantify failure of cancellation between temperature-dependent contact energy and combinatorial entropy. MF cancels exactly; these discrepancies are consequences of the specified free energies, not numerical error.

## MF is the simple cancellation case

At fixed x in MF, H = zxy is independent of r and the logarithmic entropy function L is also independent of r. Both response derivatives vanish, so formula and thermodynamic components coincide. The MF curve in Figure 9 is therefore zero within numerical precision.

For the four local-composition models, contacts depend on temperature. The derivative terms generally survive. The differences are consequences of the specified functions, not a failure of the numerical identity g = h − Ts.

## Follow the internal variable q explicitly

For R-C, H = zq and J depends on x and q. At fixed x, its total r derivative therefore has an explicit term J plus a q-response term:

Equation T19

$$
F_{\rm R-C}(x,r)=zq(x,r)+rJ(x,q(x,r))
$$

$$
F_r=J+\left(z+rJ_q\right)q_r
$$

$$
J_q=\ln\frac{q^2}{(x-q)(y-q)}=-2/r
$$

$$
F_r=J+(z-2)q_r
$$

To obtain J_q, differentiate the four contributions to B while holding x fixed. Increasing q reduces both like-contact entries and increases both unlike entries. The constant terms from differentiating P ln P cancel, leaving the logarithm of the contact odds. L has no q dependence, so J_q equals B_q. The closure supplies that logarithm as −2/r.

Equation E18

$$
\left(\frac{\partial F_{\rm R-C}}{\partial q}\right)_{x,r}=z+r\ln\frac{q^2}{(x-q)(y-q)}=z-2
$$

$$
\left(\frac{\partial F_{\rm R-S}}{\partial q}\right)_{x,r}=z
$$

The first formula is the derivative of the energy/entropy functional with respect to q before treating q as the prescribed function of r, followed by evaluation on that closure. At z = 6 it equals four, rather than zero. For R-S, the entropy term L has no q dependence, so that derivative is simply z.

## What stationarity would have allowed

If an internal variable truly minimized the same potential at every x and r, the coefficient multiplying its response derivative would vanish at that minimum. One could then omit that internal-response term when differentiating the minimized value. This is the reason stationarity must be proved for the same functional before using that simplification.

For the R-C closure here, the coefficient vanishes at z = 2, not at the default z = 6. Thus the full response must be retained. This statement does not silently substitute a different entropy or contact model; it explains the five functions actually used in the calculation.

> Checkpoint. Suppose a calculation freezes q while taking a temperature derivative. Will it reproduce Figure 9? Generally no. It discards precisely the internal response that produces the difference. The correct derivative compares complete model states at nearby temperatures.

# 15. How quickly does a coexistence composition move? Research Figure 10

A phase boundary tells us a coexistence composition at each temperature. Its slope tells us how sensitively that composition responds to temperature. This is useful in the dilute wings and near changes in phase topology, where a small visual displacement can represent a large relative concentration change.

This chapter is a calculus bridge. First understand the picture: the common tangent and both of its contact points move together as temperature changes. Then follow the algebra in four steps.

## Step 1: name the common tangent slope

Write σ for the slope of the supporting line to F, computed from its two endpoints. It depends on r. At both endpoints the derivative F_x equals σ. Remember that σ is not entropy; entropy remains s.

## Step 2: differentiate an endpoint condition

The left endpoint a itself depends on r. Therefore differentiating F_x(a(r),r) has two terms: the change caused by moving along composition, F_xx a_r, and the explicit reduced-temperature change, F_xr. The same applies to the right endpoint.

## Step 3: differentiate the secant relation

The secant numerator changes because F changes with r at each endpoint and because the endpoints move. Differentiating the equivalent product σ(b − a) gives matching motion terms. They cancel because the endpoint derivatives already equal σ.

Equation T20

$$
F_x(a,r)=\sigma(r),\qquad F_x(b,r)=\sigma(r)
$$

$$
F_{xx}(a,r)a_r+F_{xr}(a,r)=\sigma_r
$$

$$
\frac{d}{dr}[F(b,r)-F(a,r)]=F_r(b,r)-F_r(a,r)+\sigma(b_r-a_r)
$$

$$
\frac{d}{dr}[\sigma(b-a)]=\sigma_r(b-a)+\sigma(b_r-a_r)
$$

The first two lines encode Steps 1–2. The last two show the two sides of Step 3 before cancellation. Subtract the identical σ(b_r − a_r) contribution and divide by b − a. The result is σ_r = [F_r(b) − F_r(a)]/(b − a).

## Step 4: solve and choose a plotting coordinate

Equation E19

$$
\sigma=\frac{F(b,r)-F(a,r)}{b-a},\qquad\sigma_r=\frac{F_r(b,r)-F_r(a,r)}{b-a}
$$

$$
\frac{da}{dr}=\frac{\sigma_r-F_{xr}(a,r)}{F_{xx}(a,r)},\qquad\frac{db}{dr}=\frac{\sigma_r-F_{xr}(b,r)}{F_{xx}(b,r)}
$$

$$
\frac{dT}{dx}=\frac{\epsilon/R}{dx/dr},\qquad u=\ln\frac{x}{1-x},\qquad\frac{dT}{du}=x(1-x)\frac{dT}{dx}
$$

The second line solves the differentiated endpoint equations for da/dr and db/dr. The third converts reduced temperature to T and then changes composition coordinates from x to u. At fixed ε, dT/dr = ε/R, so dT/dx is that factor divided by dx/dr.

Here a and b are coexistence endpoints. The symbol b in these formulas does not mean inverse reduced temperature. The endpoints belong to one smooth branch pair; an event at which branches merge or split needs separate treatment.

![Research Figure 10: Coexistence slopes across composition regimes](../figures/10_binodal_slopes.png)

Research Figure 10. Slopes come from differentiating both common-tangent equations: s_r=ΔF_r/Δx, dx/dr=(s_r−F_xr)/F_xx. Values at exact critical/triple events are excluded; each smooth branch is treated separately. Right view is limited to ±150 K for readable central structure; full data are in CSV.

## How to interpret the two panels

The composition derivative dT/dx can be very large near a dilute boundary. Multiplying by x(1 − x) gives dT/du, which expresses the same boundary motion per unit change in logit rather than per unit change in mole fraction. The right panel limits its displayed range to ±150 K so central structure is readable; the CSV supplies the full values.

Near a critical point, F_xx at the coalescing endpoint goes to zero. The smooth-branch expression can become singular or require a limit; evaluating it blindly exactly at that event is inappropriate. Three-phase degeneracy also changes branch identity. The reported smooth-branch comparison excludes those exact events.

The numerical mixed derivative F_xr is evaluated with a fourth-order centered stencil and checked against an independent differentiation route. Chapter 22 derives the stencil and explains what the convergence tests establish.

> Qualitative exercise. If the A-poor coexistence composition increases as temperature rises, da/dr is positive and dT/da is positive. The mirrored A-rich endpoint moves in the opposite direction for a symmetric outer pair. A negative right-branch slope is therefore not automatically a numerical failure.

# 16. Follow the curves into a dilute limit: research Figure 11

A dilute limit is not simply a very small plotted number. It is an approximation obtained by identifying which terms dominate as x approaches zero within a stated temperature regime. A good asymptotic formula explains a trend and gives a check on the numerical solution, while making its range of validity explicit.

## Start with the mean-field stationarity equation

For the symmetric outer pair, the common tangent is horizontal, so F_x = 0. In the A-poor wing, x is much smaller than one. Then 1 − 2x is close to one and ln[x/(1 − x)] is close to ln x.

Equation T21

$$
0=F_x=z(1-2x)+r\ln[x/(1-x)]\quad{\rm (symmetric\ outer\ tangent)}
$$

$$
x\ll1:\quad1-2x\simeq1,\quad\ln[x/(1-x)]\simeq\ln x
$$

$$
r_{\rm bin}\simeq\frac{z}{\ln(1/x)},\qquad x_{\rm bin}\simeq e^{-z/r}
$$

Solving gives r_bin approximately z/ln(1/x), or equivalently x_bin approximately exp(−z/r). The approximation improves in the dilute regime; it is not intended to reproduce the entire coexistence curve or its near-critical composition.

At r = 1 and z = 6, the leading approximation is x ≈ exp(−6) ≈ 0.00247875. The exact MF endpoint is close, but not identical, because the neglected terms are still finite. The scalar equation F_x = 0 can be solved to quantify that difference.

## U-C has a different asymptotic structure

The U probabilities contain denominators involving both x and the weight w. An expansion requiring x much smaller than w is therefore more restrictive than merely x much smaller than one. In this regime the U-C potential has a leading term proportional to x times a constant plus x ln x:

Equation T22

$$
x\ll w:\quad F_{\rm U-C}\simeq x[A(r)+rw\ln x]
$$

$$
A(r)=\frac{z(1+w)}{2}-w(1+r)
$$

$$
F_x\simeq A(r)+rw(\ln x+1)=0
$$

$$
\ln x\simeq-1-\frac{A(r)}{rw}=\frac{1}{r}-\frac{z(1+w)}{2rw}
$$

Differentiate with respect to x at fixed r and set the result to zero for the dilute member of the symmetric outer pair. The extra +1 comes from the derivative of x ln x. Retaining that term is necessary to obtain the stated exponent correctly.

Equation E20

$$
r_{{\rm bin},{\rm MF}}\sim\frac{z}{\ln(1/x)}\quad (x\to0)
$$

$$
F_{\rm U-C}\sim x\left[\frac{z(1+w)}{2}-w(1+r)+rw\ln x\right]\quad(x\ll w)
$$

$$
\ln x_{{\rm bin},{\rm U-C}}\sim\frac{1}{r}-\frac{z(1+w)}{2rw}
$$

The first line summarizes the MF result. The next two state the U-C expansion and its endpoint consequence. As r decreases, w = exp(−1/r) becomes very small; the term involving 1/(rw) drives ln x to a very large negative value. Thus x becomes double-exponentially small in the low-temperature asymptotic sense, much more rapidly than the MF exponential tail.

![Research Figure 11: Dilute coexistence wings and the mean-field logarithmic limit](../figures/11_dilute_wings_and_asymptote.png)

Research Figure 11. Only resolved endpoints x<0.02. Dashed MF asymptote follows the stated regular-solution model. No shared low-temperature asymptote is imposed on the other four free energies. Domain-censored intervals are documented in phase_census.csv.

## Separate an analytic limit from a numerical cutoff

Figure 11 plots resolved numerical endpoints with x < 0.02. The dashed MF line is the stated asymptote. No common asymptotic law is assigned to all five models. The U-C analysis explains why a finite composition grid may lose the outer tail early even when the mathematical model continues to predict it.

The production domain stops at x = 10⁻¹⁰ and its mirror. A solution touching that edge is recorded as censored: the calculation has run out of composition range. It is not reported as an exact pure phase. Keeping that distinction prevents a numerical limitation from becoming a false physical conclusion.

The limits also have an order. An expansion at fixed positive r with x tending to zero is not automatically uniform as r tends to zero too, because w changes at the same time. The requirement x much smaller than w tells you what must be checked when interpreting the U-C expression.

> Reading task. Compare the left and right panels of Figure 11. Ask which differences are coordinate effects and which are model-dependent tails. Use the asymptotic expression only in the wing for which its small-parameter conditions apply.

# 17. Reentrance, three phases and off-center criticality: research Figure 12

A familiar sketch of a symmetric phase diagram has one dome centered at x = 1/2. The five specified functions show why symmetry alone does not require that topology. To understand the richer cases, distinguish a local minimum, a globally stable homogeneous phase and a coexistence interval.

## A local expansion around the center

Let δ be the displacement x − 1/2. Since each potential is symmetric, odd powers about the center vanish. The first terms of the expansion are:

Equation T23

$$
\delta=x-1/2,\qquad g(x)=g(1/2)+\frac{g_{xx}}{2}\delta^2+\frac{g_{xxxx}}{24}\delta^4+\cdots
$$

$$
g_{xx}=0,\quad g_{xxxx}<0\quad\Longrightarrow\quad{\rm not\ an\ ordinary\ critical\ point}
$$

The quadratic coefficient is the center curvature. If it is positive, sufficiently small deviations cost free energy. If it is negative, they lower it. At a zero quadratic coefficient, the fourth-order term matters. A negative fourth derivative does not give the usual ordinary critical stabilization. More distant parts of the curve can still lie below the center, so this local series never replaces the global support test.

## Analytic center-curvature checks

For R, q_x vanishes at the center and q_xx = −2w. In J_R = B_R − L, first differentiate at fixed q and then add the q response. At the center, the fixed-q second derivative is 4w and J_q = −2/r. Their combination gives J_R,xx below. For U, collect its two normalization denominators into Z_A and Z_B, and write Q for its total unlike fraction. The logarithmic sum simplifies before differentiating:

Equation T24

$$
q_x(1/2)=0,\qquad q_{xx}(1/2)=-2w
$$

$$
J_{R,xx}(1/2)=4w+\left(-\frac{2}{r}\right)(-2w)=4w+\frac{4w}{r}
$$

$$
Z_A=x+yw,\quad Z_B=y+xw,\quad Q=P^U_{AB}+P^U_{BA}=\frac{wxy(1+w)}{Z_AZ_B}
$$

$$
M_A=P^U_{AA}+P^U_{AB},\quad J_U=M_A\ln x+(1-M_A)\ln y-x\ln Z_A-y\ln Z_B-\frac{Q}{r}
$$

$$
Q_{xx}(1/2)=-\frac{32w^2}{(1+w)^3},\quad J_{U,xx}(1/2)=\frac{16w}{(1+w)^2}+\frac{32w^2}{r(1+w)^3}
$$

Here the comma in J_R,xx denotes the total composition derivative of the R entropy function. M_A is the actual U neighbor-A marginal, generally different from x. The symbols Z_A, Z_B, M_A and Q are temporary algebraic abbreviations, not new model parameters. Differentiate at fixed r, so w is constant in this calculation. Combining zq_xx or zQ_xx/2 with r times the appropriate entropy curvature gives the four report expressions:

Equation E21

$$
F_{xx,{\rm R-S}}(1/2)=4r-2zw
$$

$$
F_{xx,{\rm R-C}}(1/2)=w(4r+4-2z),\qquad r_{c,{\rm R-C}}=z/2-1\quad(z>2)
$$

$$
F_{xx,{\rm U-S}}(1/2)=4r-\frac{16zw^2}{(1+w)^3}
$$

$$
F_{xx,{\rm U-C}}(1/2)=\frac{16w[r(1+w)-(z-2)w]}{(1+w)^3}
$$

These four expressions follow by differentiating the explicit reciprocal or U contacts and then evaluating at x = 1/2. They are useful checks on the numerical derivatives. For R-C, w is positive at positive temperature, so its center-curvature zero occurs at r = z/2 − 1. With z = 6 this is r = 2, or 200 K, and in this case it is the globally stable centered ordinary critical point.

The other models can have several center thresholds, or off-center criticality at a higher temperature. A zero from one of these expressions must therefore be classified using the higher derivatives and the supporting envelope before assigning it an equilibrium meaning.

![Research Figure 12: Reentrant gaps and off-center criticality](../figures/12_reentrance_and_offcenter_criticality.png)

Research Figure 12. Stars denote ordinary critical candidates; diamonds mark local center thresholds or three-phase events from the event CSV. Center curvature zeros with negative fourth derivative are not reported as ordinary critical temperatures.

## Follow R-S through temperature

Just below its upper critical temperature, R-S has two separate coexistence gaps related by reflection. They are separated by a stable central homogeneous interval. At about 162.562 K, the side gaps join in a three-phase event involving a central composition of 1/2 and two outer compositions. Below that event, one outer gap spans the center.

At about 48.0895 K a second three-phase event changes the topology again. Below it a central stable region reappears, with coexistence gaps on its sides. This return of a stable central mixture after an intervening temperature range of demixing is reentrance.

U-S also has a stable central region at sufficiently low temperature, below its event near 48.0139 K. U-C instead has side gaps that merge near 165.122 K. Its low-temperature central positive curvature describes a locally stable but globally metastable branch, rather than the same central equilibrium remixing.

## Derive the R-S off-center critical relation

It helps to introduce v = xy because the reciprocal contact solution depends on composition through this product. Differentiating q gives q_x = (1 − 2x)/D. A further derivative produces the first expression below. The third derivative factors into a symmetry factor 1 − 2x and a bracket.

Equation T25

$$
v=xy,\quad D=\sqrt{1+4(K-1)v},\quad F_{xx,{\rm R-S}}=-\frac{2zK}{D^3}+\frac{r}{v}
$$

$$
F_{xxx,{\rm R-S}}=(1-2x)\left[\frac{12zK(K-1)}{D^5}-\frac{r}{v^2}\right]
$$

$$
x\neq1/2:\quad D^2=6(K-1)v\quad\Longrightarrow\quad v_c=\frac{1}{2(K-1)}
$$

At an off-center critical point, 1 − 2x is not zero, so the bracket must vanish. Combine that condition with F_xx = 0. Eliminating r gives D² = 6(K − 1)v. But the definition of D also gives D² = 1 + 4(K − 1)v, so v_c = 1/[2(K − 1)]. Substitution into the curvature condition yields the compact research relation:

Equation E22

$$
r_c(1-e^{-2/r_c})=\frac{z}{3\sqrt{3}},\qquad v_c=\frac{1}{2(e^{2/r_c}-1)}
$$

$$
x_c=\frac{1\pm\sqrt{1-4v_c}}{2},\qquad v_c<1/4\quad ({\rm R-S})
$$

Once r_c is found from the first line, compute v_c and solve x(1 − x) = v_c for the mirrored compositions. The requirement v_c < 1/4 makes them genuinely off center. The accepted solution still needs the positive-fourth-derivative and global-support tests; algebraic candidate conditions alone do not establish equilibrium.

## Numerical landmarks

| Model and event | Temperature and coexisting or critical compositions |
| R-S upper critical pair | 163.743082 K; x ≈ 0.297585 and 0.702415 |
| U-C upper critical pair | 200.058592 K; x ≈ 0.156606 and 0.843394 |
| R-S lower three-phase event | 48.089522 K; x ≈ 0.00000383781, 0.5, 0.99999616219 |
| R-S upper three-phase event | 162.561816 K; x ≈ 0.1922112181, 0.5, 0.8077887819 |
| U-S three-phase event | 48.013892 K; x ≈ 0.0009776252, 0.5, 0.9990223748 |
| U-C three-phase event | 165.122378 K; x ≈ 0.0203189636, 0.5, 0.9796810364 |

The negative-fourth-derivative center thresholds occur at 66.131681 and 161.534895 K for R-S, 67.878098 K for U-S, and 53.571872 and 122.770696 K for U-C. They are separate entries in the event data, rather than additional ordinary critical temperatures.

## Why three-phase amounts can be nonunique

At a three-phase event, one supporting line touches three compositions. Three phase fractions must add to one and must reproduce the overall A fraction. Those are two constraints on three unknown fractions. Without an additional specification, more than one set of amounts can satisfy them. All yield the same equilibrium g on the supporting line, but their enthalpy and entropy averages can differ while continuing to obey g = h − Ts at that temperature.

> Concept check. Does a symmetric curve force its only critical composition to be 1/2? No. Symmetry allows two mirrored off-center critical points. Does a positive center curvature prove a stable central phase? No. Check whether the center is on the global lower envelope.

# 18. Change one ingredient at a time: research Figure 13

When two calculations differ, a useful scientific comparison holds as much as possible fixed. Here we can choose pairs that share the contact rule but change entropy, or share the entropy label but change the contact rule. All comparisons retain the same ε and z unless explicitly stated.

## Compare entropy at fixed contacts

R-S and R-C use exactly the same q(x,r), so their contact-energy terms cancel in a subtraction. Their potential difference is r(J_R − L). The U pair behaves similarly with J_U. In reciprocal contacts, Chapter 5 showed J_R − L = I_R, the pair mutual information, so the C potential lies above the S potential by this correlation-dependent term at each fixed state.

A pointwise ordering of potentials does not by itself order their coexistence temperatures or predict their topology. Phase equilibrium depends on shape and supporting lines, including derivatives and relative values at different compositions.

## Compare contacts at fixed entropy label

For the S pair, the ideal-site term cancels, leaving only the contact-energy difference. For the C pair, both the contact energy and the conditional logarithmic sum change because the contact probabilities change. The exact subtractions are:

Equation E23

$$
F_{\rm R-C}-F_{\rm R-S}=r(J_R-L),\qquad F_{\rm U-C}-F_{\rm U-S}=r(J_U-L)
$$

$$
F_{\rm R-S}-F_{\rm U-S}=zq-\frac{z}{2}(P^U_{AB}+P^U_{BA})
$$

$$
F_{\rm R-C}-F_{\rm U-C}=F_{\rm R-S}-F_{\rm U-S}+r(J_R-J_U)
$$

![Research Figure 13: Pairwise comparisons isolate the entropy and contact-renormalization effects](../figures/13_pairwise_model_comparisons.png)

Research Figure 13. R-S versus R-C and U-S versus U-C vary the entropy expression at fixed contact closure. R versus U comparisons hold the entropy label fixed. These controls apply only to the explicit equations in this package.

## What the comparison reveals

With S entropy, replacing U contacts by reciprocal R contacts lowers the upper critical temperature by more than 58 K and changes a centered critical point into an off-center pair. With C entropy, the same replacement hardly changes the upper critical temperature but changes its critical compositions and the lower-temperature phase structure.

Equation T26

$$
T_{c,{\rm U-S}}-T_{c,{\rm R-S}}=58.4078538823\ {\rm K}
$$

$$
T_{c,{\rm U-C}}-T_{c,{\rm R-C}}=0.0585924988\ {\rm K}
$$

These two differences use the common calibration ε/R = 100 K. Their contrast shows that the consequence of a contact rule depends on the entropy functional attached to it. The phrases more local order and reduced unlike contacts do not, by themselves, specify an entire phase diagram.

## A good comparison paragraph names the control

For R-S versus R-C, write: contact closure and interaction parameters are fixed, while the entropy functional changes. For R-S versus U-S, write: the entropy function and interaction parameters are fixed, while the local contact rule changes. For R-C versus U-C, add that the conditional entropy itself responds to the changed contact population.

This disciplined wording helps avoid an attribution error: crediting one ingredient for an effect caused by changing two ingredients together. It also explains why fitting ε to force one upper T_c to match would obscure the original common-energy comparison.

> Study task. Select only R-C and U-C in the explorer. First inspect physical temperature, then logit composition. Can you find a visible difference even though the upper critical temperatures nearly coincide? Predict where to look before changing the view: critical composition and lower-temperature intervals are stronger discriminators than the maximum temperature alone.

# 19. Put the pieces together at low and high temperature: research Figure 14

The last research figure compares thermodynamic components at 40 K and 330 K. These lie below and above all five upper critical temperatures, respectively. This is a useful final test of whether we can connect free-energy shape, phase topology and component averages.

![Research Figure 14: Components below and above all upper critical temperatures](../figures/14_components_low_and_high_temperature.png)

Research Figure 14. At 40 K all five functions lie below their upper critical temperatures, with distinct possible phase topologies. At 330 K all are above them. Solid: homogeneous thermodynamic components; dashed: lever-rule equilibrium. Censored low-temperature intervals remain truncated-domain approximations, explicitly flagged in the CSV. These are total derivative h and s, not the inserted formula ingredients.

## At 330 K

All five models are above their highest ordinary critical temperature for the shared parameter set. The equilibrium curves coincide with their homogeneous counterparts. The free-energy curve is not lowered by replacing a homogeneous composition with two coexisting endpoint phases in the computed comparison.

The enthalpy and entropy curves can still differ between models. Being single-phase does not make their local contacts or thermodynamic components identical. In particular, a contact-weight dependence on temperature remains even outside the coexistence region.

## At 40 K

All five models are below their upper critical temperatures, but that statement does not tell us the state at every composition. R-S and U-S can have reentrant stable central regions. Other compositions lie in coexistence gaps. U-C’s central local behavior must still be judged against its outer globally stable split.

Read a dashed component segment as an amount-weighted mixture of endpoint values at the same T. Do not read it as the enthalpy or entropy of a homogeneous sample at the overall composition. The lever rule changes phase amounts while preserving the total A fraction.

Very low outer compositions can exceed the numerical range, especially for U-C. At 40 K, an equilibrium segment limited by the composition cutoff is a truncated-domain approximation with an explicit flag in the CSV. It should not be presented as a precisely resolved pure-component endpoint.

## Trace one physical statement through the entire guide

Start with unlike contacts costing ε. Use a contact rule to determine local probabilities. Combine those with a specified entropy to form F. Find the globally supporting envelope to determine coexistence. Differentiate the full temperature-dependent potential to determine h and s. Finally average components using the actual phase amounts.

Each step has its own assumptions and checks. Omitting one can produce a plausible-looking but inconsistent interpretation: freezing contacts in a temperature derivative, interpreting a spinodal as a binodal, or treating a local central minimum as globally stable all change the conclusion.

> Final figure checkpoint. Can you explain all six panels without introducing any new definition? The top and bottom rows use the same g, h and s as Figure 8, the same lever rule, the same five potentials and the same calibration. Only the temperature changes. That continuity is the purpose of keeping the notation fixed throughout the learning edition.

The remaining chapters provide the computational bridge. They explain how the numerical evaluation avoids cancellation, how contact derivatives are obtained, and how independent benchmark values help detect mistakes. You can read them after the main physical story without losing the meaning of the research figures.

# 20. How a correct formula can be evaluated inaccurately

The research equations define continuous mathematical functions, but a computer stores numbers with finite precision. This chapter explains two practical issues: subtracting nearly equal numbers and searching for all coexistence intervals. These are numerical questions, distinct from changing the physics of the model.

## Cancellation in the reciprocal root

The direct quadratic formula for q contains D − 1. At high temperature K is close to one, so D is close to one too. If two rounded numbers agree in their leading digits, subtracting them can lose the small difference we need. Rationalizing the numerator replaces that subtraction by a division involving 1 + D.

Chapter 4 derived q = 2xy/(1 + D). For very small w, a second algebraically equivalent expression scales the denominator by w rather than constructing a large K. Like-contact entries such as x − q can also suffer cancellation in dilute cases. The report supplies positive-term alternatives:

Equation E24

$$
q=\frac{2wxy}{w+\sqrt{w^2+4(1-w^2)xy}}
$$

$$
d_0=1+D,\quad P_{AA}=\frac{2x^2}{d_0}\left(1+\frac{2(K-1)y}{d_0}\right)
$$

$$
P_{BB}=\frac{2y^2}{d_0}\left(1+\frac{2(K-1)x}{d_0}\right)
$$

The first line follows by multiplying the numerator and denominator of the D expression by w, using K = w⁻². The next lines avoid directly subtracting q from x or y. These formulas describe the same probabilities; they are not new contact models.

No finite-precision formula solves every possible extreme parameter range. The expressions involving K still require K to be representable; the w-scaled form is useful when K would become large. The calculation’s domain and parameter limits are recorded rather than replaced by unsupported infinite-range claims.

## A convex hull is a geometric search tool

Imagine sampling g at many compositions and stretching a string underneath the plotted points. The lower convex hull identifies which sampled points support the lowest piecewise-linear boundary. Long hull edges that skip intermediate sampled points bracket possible two-phase gaps.

The engine then refines the two endpoints by solving the common-tangent equations. It keeps endpoints distinct to avoid the trivial solution a = b, checks their tangent residuals, and tests whether the supporting line stays below the sampled curve. A numerical root is accepted as an equilibrium candidate only after those additional checks.

Multiple gaps are allowed from the beginning. This matters for the R-S and U-S reentrant regions and the off-center critical pairs. Searching only for one symmetric outer pair would miss part of the specified models’ behavior.

## Understand a status flag before plotting a row

A censored interval touches the composition cutoff, so its true endpoint may lie beyond the numerical domain. An unrefined interval did not meet the desired tangent-refinement threshold. Such records are useful diagnostics, but they are filtered out of the precision binodal plots.

The production CSV includes 112 cutoff-limited intervals and 24 uncensored endpoint rows that fail the refinement threshold. Keeping those records makes it possible to see where the numerical calculation becomes limited. Their presence does not authorize interpreting them as precise phase boundaries.

> Practical rule. For a precision coexistence plot, select rows with censored=False and refined=True. Use gap_id only within a temperature; it is a local interval label, not a permanent branch identity across mergers or splits. Both endpoint sides and all mirrored compositions are already present.

## What a grid check can and cannot establish

Doubling the composition grid changes the accepted endpoints by at most about 8.56 × 10⁻¹⁰ in eleven selected cases. That is useful evidence that those resolved endpoints are converged. It is not a proof that every possible narrow gap at every possible parameter value has been found. Global support is assessed on a finite sampled domain.

Scientific reporting should separate the exact model definition, the numerical procedure and the demonstrated accuracy. An algebraic identity can be exact while a plotted curve still has sampling and refinement limits.

# 21. Derive the contact-temperature response

This optional chapter supplies the calculus behind the contact response used in the thermodynamic components and the browser explorer. It uses b = 1/r as inverse reduced temperature. Here b is not a coexistence endpoint.

## Reciprocal contacts: logarithmic differentiation

Start from the odds relation q²/[(x − q)(y − q)] = exp(−2b). Taking logarithms turns the product and quotient into sums. At fixed x, both x and y stay constant, while q changes with b. Differentiating a term −ln(x − q) gives a positive q_b/(x − q), because its inner derivative is −q_b.

Equation T27

$$
2\ln q-\ln(x-q)-\ln(y-q)=-2b
$$

$$
\left(\frac{2}{q}+\frac{1}{x-q}+\frac{1}{y-q}\right)q_b=-2
$$

$$
\frac{db}{dT}=-\frac{b}{T},\qquad\frac{db}{dr}=-\frac{1}{r^2}
$$

Solve the middle line for q_b. The denominator is positive for interior positive probabilities, so q_b is negative. Increasing inverse reduced temperature corresponds to decreasing T, and it reduces reciprocal unlike contacts as expected from their positive energy cost.

The last line converts derivatives in b to derivatives in T or r. It follows from b = ε/(RT) with ε held fixed. The negative sign is essential: b decreases as temperature rises.

## Independently normalized contacts: a logistic derivative

For a central A, the unlike conditional fraction is u_A = yw/(x + yw). For a central B it is u_B = xw/(y + xw). These u_A and u_B are temporary contact-fraction symbols, not the logit coordinate u from Figure 4.

Because w = exp(−b), dw/db = −w. Apply the quotient rule to either fraction. The resulting numerator factors into the unlike probability times its complementary like probability:

Equation E26

$$
\frac{\partial q}{\partial b}=-\frac{2}{2/q+1/(x-q)+1/(y-q)}
$$

$$
u_A=C^U_{B\mid A},\quad u_B=C^U_{A\mid B},\qquad\frac{\partial u_j}{\partial b}=-u_j(1-u_j)
$$

Both unlike conditional fractions therefore decrease as b increases. The derivative has largest magnitude near a conditional probability of one half and becomes small near zero or one. The contact construction stays normalized under differentiation because the two conditional derivatives in a column add to zero.

## Translate response into h and s

Begin with g = h_form(b) − T s_form(b), still at fixed composition. Differentiating with respect to T gives h_form,T − s_form − T s_form,T. The derivative-based entropy is the negative of this expression. Replace each temperature derivative of a contact-dependent term using db/dT = −b/T.

Equation E27

$$
s=s_{\rm form}+\frac{b}{T}\frac{\partial h_{\rm form}}{\partial b}-b\frac{\partial s_{\rm form}}{\partial b}
$$

$$
h=h_{\rm form}+b\frac{\partial h_{\rm form}}{\partial b}-Tb\frac{\partial s_{\rm form}}{\partial b}
$$

$$
\frac{\partial s_C}{\partial b}=-R\sum_{ij}\frac{\partial P_{ij}}{\partial b}\ln C_{i\mid j}
$$

The first line is the resulting entropy. Substituting it into h = g + Ts gives the second line. Both are exactly the same total derivatives as s = −RF_r and h = ε(F − rF_r), simply expressed through b for convenient browser evaluation.

To obtain the last line, differentiate s_C = −RΣ P ln C. The derivative produces a P_b ln C term plus P C_b/C. Since P = x_j C, the latter sums to Σ_j x_j Σ_i C_b, which vanishes because each conditional column remains normalized. What remains is the explicit weighted-log expression shown.

## Check the meaning of a derivative numerically

At a chosen x and r, evaluate the complete free energy at two nearby temperatures, recomputing contacts both times. Divide their difference by the temperature difference. The negative of this slope should approach the thermodynamic entropy as the spacing becomes small enough to control truncation error but not so small that roundoff dominates.

Repeat the same finite difference while artificially freezing the original contacts. The result generally differs. This experiment demonstrates the chain rule in the actual model, rather than merely naming it.

> Sign check. At fixed x, q_b < 0 and db/dT < 0, so q_T > 0. The reciprocal unlike-contact fraction rises with temperature. This does not imply that the thermodynamic enthalpy is simply zεq: the response of the chosen entropy functional still enters the derivative-based decomposition.

# 22. Numerical derivatives and reproducible benchmarks

The final methods equations can look formidable because they compress a numerical procedure into a few lines. This chapter unpacks them. The goal is not to require programming experience; it is to understand what is being approximated and why independent checks matter.

## Finite differences come from a local series

A Taylor series approximates a smooth function near a point by a polynomial. Evaluating that polynomial at r + d and r − d cancels some terms in their difference. This produces the familiar centered slope estimate. A suitable combination at spacings d and 2d cancels more error terms:

Equation T28

$$
f(r+d)=f(r)+d f^{\prime}(r)+\frac{d^2}{2}f^{\prime\prime}(r)+\cdots
$$

$$
\frac{f(r+d)-f(r-d)}{2d}=f^{\prime}(r)+O(d^2)
$$

$$
\frac{-f(r+2d)+8f(r+d)-8f(r-d)+f(r-2d)}{12d}=f^{\prime}(r)+O(d^4)
$$

The notation O(d²) means the leading remaining error scales like d squared as d becomes small, under the smoothness assumptions of the expansion. The fourth-order combination has leading truncation error scaling as d to the fourth power. It does not mean every computed value has four correct decimal places.

The report applies this stencil to F_x as a function of r, at a fixed endpoint composition, to obtain the mixed derivative F_xr used in the slope formula:

Equation E25

$$
F_{xr}\simeq\frac{-F_x(r+2d)+8F_x(r+d)-8F_x(r-d)+F_x(r-2d)}{12d}
$$

$$
d=\max(10^{-5},10^{-4}r)
$$

The step is max(10⁻⁵, 10⁻⁴r). A smaller step reduces truncation error only until finite-precision subtraction becomes important. The chosen stencil is checked against an independent complex-step evaluation in the numerical validation; the latter is a separate mathematical differentiation technique and is not required to follow the phase-diagram derivation.

## Curvature on a nonuniform grid

Near the pure-component endpoints the grid has closely spaced logarithmic points, while the center uses a more nearly uniform spacing. A simple equal-spacing second-difference formula would be inappropriate across changing spacings. Instead compare the two neighboring secant slopes and divide by an average distance:

Equation E28

$$
g_{xx,i}\simeq\frac{2}{x_{i+1}-x_{i-1}}\left[\frac{g_{i+1}-g_i}{x_{i+1}-x_i}-\frac{g_i-g_{i-1}}{x_i-x_{i-1}}\right]
$$

This estimate locates sign changes in the explorer’s sampled curvature and hence its spinodal overlay. It is a finite-grid approximation. The precision numerical engine uses propagated derivatives of the explicit functions, so the explorer overlay and the refined research traces have different numerical roles.

## Taylor coefficients as a bookkeeping device

Suppose a function is stored locally as polynomial coefficients a_0, a_1, a_2 and so forth. The coefficients include factorial denominators, so the second coefficient is half the second derivative. Products of two polynomials automatically collect terms of the same power:

Equation T29

$$
f(x+d)=a_0+a_1d+a_2d^2+\cdots,\quad a_0=f(x),\quad a_1=f_x(x),\quad a_2=f_{xx}(x)/2
$$

$$
(1+2d)(3+4d)=3+10d+8d^2
$$

The small multiplication in the second line gives a concrete example: the coefficient of d is 1 × 4 + 2 × 3 = 10. For a quotient, choose its coefficients so multiplying back by the denominator reproduces the numerator. Exponentials and logarithms follow from their derivative identities. These rules lead to the engine’s recurrences:

Equation E29

$$
a_n=\frac{f^{(n)}}{n!},\qquad (ab)_n=\sum_{k=0}^n a_kb_{n-k}
$$

$$
c=a/b:\quad c_0=a_0/b_0,\quad c_n=\frac{a_n-\sum_{k=1}^n b_kc_{n-k}}{b_0}
$$

$$
c=e^a:\quad c_0=e^{a_0},\quad c_n=\frac{1}{n}\sum_{k=1}^n ka_kc_{n-k}
$$

$$
c=\ln a:\quad c_0=\ln a_0,\quad c^{\prime}=a^{\prime}/a,\qquad\sqrt{a}=e^{(\ln a)/2}
$$

Read the first line as the product rule for entire truncated polynomials. In the quotient recurrence, c_n is solved using already known lower coefficients. For the exponential recurrence, the identity (e^a)′ = a′e^a supplies the coefficients. The logarithm uses c′ = a′/a, and the square root is computed as exp[(ln a)/2].

Multiplying coefficient n by n! recovers the nth derivative. The method propagates derivatives through the same explicit contact functions as the function values, up to the required order. It avoids inventing a separate free-energy formula for the derivatives. The mixed slope derivative F_xr still uses the explicit finite-difference stencil stated above.

## What has been checked

| Check | Recorded result for the research calculation |
| Main numerical checks | 42 out of 42 pass |
| Selected grid-doubling cases | Maximum endpoint shift about 8.56 × 10⁻¹⁰ |
| Accepted tangent residual | Maximum 1.505 × 10⁻⁷ in dimensionless F_x |
| Endpoint slope comparison | 30 endpoints; scaled error at most 2.30 × 10⁻⁶ |
| Mixed derivative comparison | Scaled error at most 3.75 × 10⁻¹² |
| Python/browser scalar agreement | 135 comparisons; maximum scaled difference 1.48 × 10⁻¹³ |
| Browser multi-gap fixtures | 6 out of 6 pass |

The research validation scripts define the scaling and thresholds for each test. Read a residual together with its units, scaling and acceptance criterion. A small number without that context is not an accuracy claim.

For a simple independent scalar comparison, you can use absolute error or the following explicitly defined scaled error:

Equation T30

$$
e_{\rm abs}=|v_{\rm computed}-v_{\rm reference}|,\qquad e_{\rm scaled}=\frac{|v_{\rm computed}-v_{\rm reference}|}{\max(1,|v_{\rm reference}|)}
$$

The denominator avoids dividing by a reference value close to zero. This teaching definition illustrates one common convention; the supplied research test records remain authoritative for the conventions used in each of their checks.

## Reproduce a benchmark before drawing a conclusion

Use the MF values from E30 in Chapter 9: the binodal and spinodal at x = 0.1, and g, h and s at x = 1/2 and 300 K. Then compare contact normalization, reciprocity and the identity g = h − Ts as separate tests. Passing one does not automatically establish the others.

The reference package includes validation_benchmarks.csv and slope_validation.csv so these checks can be made without reading values from an image. The undergraduate edition preserves every research CSV byte-for-byte. Teaching schematics and extra derivations have their own checks and never replace the precision dataset.

# 23. A guided laboratory with the explorer and CSV data

Learning a model means making predictions and checking them. This chapter turns the supplied plots and interactive explorer into a sequence of short experiments. None requires programming. Write down your prediction before moving a slider or reading a numerical result.

## Open the tools

Open widgets/index.html in a browser. It works offline. The same five functions are implemented in the explorer. Its phase boundaries use 65 temperatures and 999 compositions, so they are grid estimates rather than the fully refined endpoints in the research CSV.

Use the free-energy view for a single-temperature curve, and the phase view to follow coexistence over temperature. The contact/entropy view tests local probabilities and entropy definitions. The visible equations provide the exact conventions rather than relying on a model name alone.

## Experiment 1: energy versus entropy

Select MF, use z = 6 and ε/R = 100 K, and compare the free energy at 100, 250 and 330 K. Predict the center curvature and whether a phase split can lower the free energy. At 100 and 250 K MF is below its 300 K critical point; at 330 K it is above it. Notice that a homogeneous free-energy value below zero does not itself rule out a still lower two-phase state.

## Experiment 2: distinguish amounts from compositions

At a fixed subcritical MF temperature, identify the two endpoints. Choose two different overall compositions between them. Predict which phase becomes more abundant as the overall A fraction rises. The endpoint compositions at that fixed temperature stay the same; λ decreases as x̄ moves toward the A-rich endpoint. Use the lever rule to verify your chosen values.

## Experiment 3: temperature scaling

Record a recognizable phase feature, double ε at fixed z and model, and predict its new physical temperature before recalculating. It should double. Switch to r = RT/ε and predict the curves will coincide within the explorer’s sampling accuracy. Do not confuse this exact model scaling with changing z.

## Experiment 4: why the logit view exists

Inspect one set of coexistence boundaries on linear and logit composition axes. The endpoints must represent the same compositions. Look at the dilute wings and at any narrow central structures. Record one feature that becomes easier to see after the axis change, and explain why no physical prediction changed.

## Experiment 5: contact balance

Compare R and U away from x = 1/2, for example near x = 0.2 and r = 1. Predict which rule will have a nonzero reciprocity or neighbor-balance residual. Compare with Schematic S3. Then approach x = 1/2 and verify their agreement at that special composition.

## Experiment 6: compare thermodynamic and inserted components

In a local-composition model, inspect h_form and h_thermo or the corresponding entropy quantities where available. Use the separate CSV columns to make the same comparison precisely. Predict that the MF difference is zero, while the local-model difference generally is not. Check whether Δh = TΔs at a fixed state using the differences in Figure 9.

## Experiment 7: search for reentrance

For R-S, compare temperatures above and below the event near 48.0895 K while paying attention to the central composition region. The explorer’s coarse temperature scan can miss a narrow feature, so use the free-energy view at a chosen temperature and compare with Research Figure 12 and phase_census.csv. A coarse plot’s failure to resolve a region is not evidence that the precision calculation lacked it.

## Experiment 8: test the nearly equal critical temperatures

Compare R-C and U-C. Predict that their upper temperatures will look similar, then inspect the critical compositions and lower-temperature intervals. Explain why changing ε to match T_c cannot remove those composition and topology differences.

## Plot a precision curve from CSV without writing code

Open data/binodal.csv in a spreadsheet or plotting application. Keep model, T_K, x, gap_id, side, censored and refined. Filter one model and select censored=False and refined=True. Make a scatter plot of x horizontally and T_K vertically. Do not join every row into one line: multiple intervals and branch events can otherwise create false connections.

To compare spinodals, add the corresponding model rows from spinodal.csv as a separate faint symbol series. To change to logit, use the exported ln_x_over_one_minus_x column. To use reduced temperature, use r. Both mirrored endpoints are already present; do not mirror them a second time.

For component plots, open free_energy_components_and_equilibrium.csv. Filter one model and one T_K. Select x and one of the homogeneous or equilibrium g, h or s columns. Column names distinguish formula from thermodynamic components and include units. Consult DATA_DICTIONARY.md before changing filters or comparing different quantities.

| File | What you can investigate |
| binodal.csv | Coexistence endpoints, branch slopes and refinement flags |
| spinodal.csv | Local curvature-zero boundaries |
| phase_census.csv | Number of gaps and numerical limitations by temperature |
| critical_and_triple_events.csv | Critical points, center thresholds and three-phase events |
| free_energy_components_and_equilibrium.csv | Contacts, component curves and equilibrium averages |
| epsilon_temperature_scaling.csv | Physical-temperature rescaling at fixed reduced states |
| validation_benchmarks.csv | Independent scalar checks |
| slope_validation.csv | Comparison of endpoint slopes from separate methods |

## Exercises: try these before reading the next chapter

1. A sample contains 30 A and 70 B sites. Find x, y and the total number of directed neighbor observations if z = 6. How many undirected bonds does that counting represent?

2. At x = 1/2, z = 6 and ε/R = 100 K, compute the MF contact enthalpy and ideal-site entropy. Use them to find homogeneous g at 100 K and 300 K.

3. For MF at x = 0.1, calculate T_bin and T_sp. Explain why the two answers differ.

4. Two illustrative coexisting phases have a = 0.1 and b = 0.9. For overall x̄ = 0.3, find both phase amounts. Then repeat for x̄ = 0.7.

5. At x = 0.01, calculate u. Predict the value at x = 0.99 without repeating the logarithm. Explain how dT/du relates to dT/dx at the first composition.

6. At equimolar composition and r = 1, calculate q, both unlike joint probabilities and the conditional unlike-neighbor probability for R. Compare with random contacts.

7. Explain why the equality J = B − L holds for U even though the expression B − 2L is not generally its mutual information relative to two bulk marginals.

8. Someone reports a center-curvature zero with g_xxxx < 0 as an ordinary critical point. Identify the missing conditions and explain why a global support test is still needed.

9. The R-S upper critical temperature is 163.7430816 K at ε/R = 100 K. Predict it at ε/R = 150 K, and state whether the critical compositions change at fixed z and model.

10. At one local-model state, s_thermo − s_form = 0.8 J mol⁻¹ K⁻¹ and T = 100 K. What is h_thermo − h_form? Does this difference invalidate g = h − Ts?

11. A numerical endpoint lies exactly at x = 10⁻¹⁰ and is marked censored. What conclusion may you draw, and what conclusion may you not draw?

12. Explain why a three-phase event can have unique g but nonunique h and s at the same overall composition. State the two material constraints and the number of phase-fraction unknowns.

# 24. Worked answers, glossary and further study

Use the answers to check reasoning as well as arithmetic. Small rounding differences are harmless; inconsistent units, a missing factor of two, or mixing a homogeneous quantity with a phase average are substantive differences.

## Worked answers

1. N = 100, x = 0.3 and y = 0.7. Nz = 600 directed observations represent Nz/2 = 300 undirected bonds. A literal finite cluster can have boundary corrections; the model uses a uniform bulk coordination.

2. The MF enthalpy is zε/4 = 1247.1693927 J/mol. The entropy is R ln 2 = 5.7631463 J mol⁻¹ K⁻¹. At 100 K, g ≈ 670.8547606 J/mol. At 300 K, g ≈ −481.7745038 J/mol. At 100 K phase separation lowers this homogeneous free energy.

3. The binodal reduced temperature is 4.8/ln 9 ≈ 2.18457414, giving T_bin ≈ 218.457414 K. The spinodal reduced temperature is 2zxy = 1.08, giving T_sp = 108 K. The binodal tests whether a finite phase split has lower free energy; the spinodal tests the sign of the response to infinitesimal composition changes.

4. For x̄ = 0.3, λ = (0.9 − 0.3)/0.8 = 0.75, so the A-poor phase contains 75 percent of the material and the A-rich phase 25 percent. For x̄ = 0.7 the fractions reverse. The endpoints stay fixed.

5. At x = 0.01, u = ln(0.01/0.99) ≈ −4.59511985. At 0.99 the value is +4.59511985. The coordinate conversion gives dT/du = 0.01 × 0.99 × dT/dx = 0.0099 × dT/dx at the A-poor point. The slope changes because its coordinate changed.

6. The weight is w = exp(−1) ≈ 0.36787944. Thus q = w/[2(1 + w)] ≈ 0.13447071. P_AB = P_BA = q. The conditional unlike probability is q/(1/2) = 0.26894142. Random contacts would give each unlike joint entry 0.25 and the conditional unlike probability 0.5.

7. The derivation of B = L + J uses only P_ij = x_j C_(i|j) and Σ_i C_(i|j) = 1. Those properties hold for U. Interpreting B − 2L as mutual information with two bulk marginals additionally requires the neighbor marginal to equal x_i, which U generally does not satisfy.

8. Ordinary criticality requires g_xx = g_xxx = 0, a positive stabilizing fourth derivative and a globally stable branch in this smooth ordinary case. Negative g_xxxx fails the local ordinary-critical test. Even a positive fourth derivative cannot prove that a distant phase split does not have lower free energy; the supporting envelope establishes that global condition.

9. The energy scale is multiplied by 1.5, so T_c becomes 245.6146224 K. Its critical compositions stay approximately 0.29758543 and 0.70241457 for the same z and model definition. The same r is preserved.

10. The enthalpy difference is T times the entropy difference: 80 J/mol. Both pairs still reconstruct the same g. The discrepancy shows that the inserted terms are not individually the full derivative-based thermodynamic components at that state.

11. The true endpoint may be below the numerical composition cutoff. You may not declare that the endpoint is exactly pure A-free material or that coexistence disappears below that temperature.

12. Three phase fractions give three unknowns. They sum to one and their composition-weighted sum equals x̄, giving two material constraints. When one supporting line touches all three phases, every admissible combination on that line has the same equilibrium g. Different fractions can yield different h and s while obeying g = h − Ts at the event temperature.

## A compact glossary

| Term | Meaning in this resource |
| Binodal | Boundary of globally supported two-phase coexistence |
| Boltzmann weight | Relative factor exp(−ε/RT) before local normalization |
| Censored endpoint | Endpoint limited by the numerical composition cutoff |
| Chemical potential | Free-energy change per mole of a species added at the stated constraints |
| Conditional probability | Neighbor probability given the central species |
| Conditional entropy | Uncertainty in the neighbor after the center species is specified |
| Contact closure | Explicit rule supplying local contact probabilities from x and T |
| Convex curve | Curve lying below its secants locally and globally on a convex interval |
| Convex envelope | Lowest free energy available by allowed homogeneous states and phase combinations |
| Critical point | Coalescence of equilibrium phases satisfying the stated ordinary-critical tests |
| Curvature | Second composition derivative of free energy |
| Dimensionless | Expressed as a ratio with physical units canceled |
| Equimolar | Equal mole fractions: x = y = 1/2 |
| Formula component | Energy or entropy term inserted into the explicit potential |
| Globally stable | On the lowest allowed free-energy envelope at the specified overall composition |
| Homogeneous | One macroscopic composition throughout the state under discussion |
| Lever rule | Material-balance relation giving amounts of coexisting endpoint phases |
| Local stability | Resistance to sufficiently small composition changes |
| Logit | Natural logarithm of x/(1 − x) |
| Mean field | Random independent contacts in this five-model comparison |
| Metastable | Locally stable but above some globally favorable phase combination |
| Mixing reference | Pure-component mixing contributions are assigned zero |
| Normalization | Requiring an exhaustive set of probabilities to sum to one |
| Reciprocity | Equal P_AB and P_BA for the reciprocal directed-bond population |
| Reentrance | Return of a phase region after an intervening range with different equilibrium topology |
| Residual | Difference between a computed value and a condition that should hold |
| Spinodal | Local curvature-zero boundary separating convex and concave behavior |
| Supporting tangent | A tangent line lying below the whole tested free-energy curve |
| Thermodynamic component | h or s obtained by the total temperature derivative of the chosen g |
| Three-phase event | One globally supporting line touching three compositions at the event temperature |

## Where to go next

First reproduce the MF benchmark values without looking at the answers. Then choose one pairwise comparison and explain it with the contact and entropy controls stated explicitly. Finally reproduce a research phase plot from the CSV, including the correct endpoint filters, and compare it with the explorer’s coarser estimate.

The equation crosswalk in guide/equation_coverage.json identifies the chapter containing every E group. The complete Eric report and its calculation files are preserved under reference/eric-report/. The student guide’s editable chapter sources are in chapters/, and reproducibility/build_guide.py rebuilds the illustrated PDF and offline HTML from them. The diagram builder separately regenerates S1–S8.

## Reference and scope

E. B. Sirota, Local-composition model notes (2026), unpublished research notes, is the approved underlying model material. The accompanying Eric-facing paper specifies the WM-1 five-potential calculation and its numerical checks. The counting arguments, algebra and calculus in this learning edition are local derivations of those definitions.

The illustrated arrangements are pedagogical schematics, not molecular simulations or experimental observations. No external research material, fitted dataset, additional physical interaction or new contact parameter has been introduced. The mathematical consequences are developed as far as the selected definitions support; alternative meanings of an entropy label would define a different model rather than an unannounced correction here.

# Equation crosswalk to the Eric report

Every research equation is reproduced without alteration. E labels match the equation groups of the Eric report; the chapter column identifies the lesson that develops the equation. Additional T equations supply intermediate teaching steps.

| Research equation | Topic | Learning chapter |
| E1 | notation | Chapter 2 |
| E2 | parameters | Chapter 3 |
| E3 | rcontacts | Chapter 4 |
| E4 | ucontacts | Chapter 4 |
| E5 | constraints | Chapter 4 |
| E6 | entropy | Chapter 5 |
| E7 | potentials | Chapter 6 |
| E8 | equilibrium | Chapter 7 |
| E9 | chemical | Chapter 7 |
| E10 | critical | Chapter 8 |
| E11 | logit | Chapter 10 |
| E12 | mf | Chapter 9 |
| E13 | critical scale | Chapter 11 |
| E14 | scaling | Chapter 12 |
| E15 | components | Chapter 13 |
| E16 | lever | Chapter 13 |
| E17 | mismatch | Chapter 14 |
| E18 | stationarity | Chapter 14 |
| E19 | slopes | Chapter 15 |
| E20 | tails | Chapter 16 |
| E21 | centercurvature | Chapter 17 |
| E22 | offcenter | Chapter 17 |
| E23 | pairwise | Chapter 18 |
| E24 | stable | Chapter 20 |
| E25 | fd | Chapter 22 |
| E26 | contact derivatives | Chapter 21 |
| E27 | widget thermo | Chapter 21 |
| E28 | grid curvature | Chapter 22 |
| E29 | ad | Chapter 22 |
| E30 | benchmarks | Chapter 9 |
