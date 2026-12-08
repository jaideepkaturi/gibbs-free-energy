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
