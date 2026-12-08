# 4. Building the contact probabilities: research Figure 1

Mean field ignores local preference. An energetic penalty for unlike neighbors suggests that unlike contacts should be less common than random mixing would predict. The two local-contact constructions in the report implement that idea differently. We will build each without changing the bulk composition.

## Read a matrix before reading the curves

Draw a two-by-two table. Its columns specify the central species, A then B. Its rows specify the neighboring species, A then B. The upper-right entry P_AB means neighbor A around center B. It does not mean center A with neighbor B.

!D conditional

The column sums are fixed because we choose centers from the bulk mixture. A physically reciprocal directed-bond population must also have the correct row sums and equal off-diagonal entries: every A–B bond can be traversed in either direction. These are distinct tests, not three ways of saying the same thing.

!S S03_probability_matrix

The schematic evaluates the actual model formulas at x = 0.2 and r = 1. Notice that fixing both column sums does not automatically fix the row sums. That observation is the key distinction between the two closures.

## R: impose reciprocal contacts

If both unlike entries equal q, the column sums determine the remaining entries. The specified symmetric Boltzmann odds rule then sets q. This odds rule is a defining assumption of the contact closure; we do not derive it by minimizing each of the five later free energies.

!E rcontacts

To solve it, multiply through by the denominator and introduce K = w⁻². Since x + y = 1, the resulting equation is only quadratic in q:

!D rquadratic

The nonnegative root is selected because probabilities cannot be negative. The rationalized expression 2xy/(1 + D) avoids subtracting nearly equal numbers when the interaction becomes weak. At very high temperature, the weight approaches one and q approaches xy, recovering random contacts. That is a useful physical and numerical check.

## U: normalize each center separately

For a central A, the raw neighbor weights are x for A and yw for B. Divide each by their sum x + yw. For a central B, the corresponding weights are xw and y. Divide by y + xw. This constructs four conditional probabilities, each column summing to one.

!E ucontacts

Multiplying each conditional column by its central fraction gives P^U. The separate normalizations generally do not produce the reciprocal bond population required by the other marginal. U is the explicitly specified independently normalized two-fluid local-fraction model. It is distinct from the conventional NRTL excess-Gibbs parameterization; no additional NRTL parameter is assumed here.

!E constraints

The three equations above summarize normalization, neighbor balance and reciprocity. R satisfies all three. U satisfies the first and the central marginal by construction, but generally fails the other two away from x = 1/2. This limitation belongs to the specified construction; it is not an arithmetic mistake to fix by silently changing the formulas.

!F 1

## How to read Figure 1

First compare the contact populations and the reciprocity/balance diagnostics. A residual is a quantity that should be zero if a condition holds. A visibly nonzero U residual means its independently normalized local neighborhoods do not constitute the same reciprocal population as R.

Next inspect the dilute conditional ratios. Conditional probabilities divide by the probability of the specified center. For example C_(B|A) = P_BA/x. The ratio P_AB/x gives the same number only if P_AB = P_BA. Confusing the indices can hide precisely the effect the figure tests.

At equimolar composition both rules agree:

!D equimolar

> Worked check. At r = 1, q ≈ 0.134471 and C_(B|A) ≈ 0.268941. The reciprocal unlike fraction is 2q ≈ 0.268941, below the random equimolar value 0.5. Both statements are compatible because one concerns joint oriented probabilities and the other a conditional or total unlike fraction at this special composition.
