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
