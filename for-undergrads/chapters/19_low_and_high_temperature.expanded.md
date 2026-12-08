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
