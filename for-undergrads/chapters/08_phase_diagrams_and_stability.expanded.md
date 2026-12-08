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
