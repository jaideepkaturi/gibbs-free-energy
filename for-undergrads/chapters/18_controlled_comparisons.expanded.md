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
