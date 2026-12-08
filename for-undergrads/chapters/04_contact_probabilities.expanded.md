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
