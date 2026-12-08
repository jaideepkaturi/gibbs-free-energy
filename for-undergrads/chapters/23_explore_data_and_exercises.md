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
