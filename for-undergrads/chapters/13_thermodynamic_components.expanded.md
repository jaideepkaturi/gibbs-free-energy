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
