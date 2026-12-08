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
