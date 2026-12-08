Subject: Phase-diagram comparisons: entropy and contact-energy conventions
To: eric.b.sirota@exxonmobil.com

Hi Eric,

I have a first set of the five-model comparisons, including the phase diagrams, dilute wings, boundary slopes, temperature scaling, and free-energy components. I’ve also put together the CSV data and an interactive parameter explorer.

Before the next iteration, could you confirm four conventions?

1. **Entropy definitions.** I have used ideal single-site mixing entropy for “single entropy,” and one conditional-neighbor entropy per site for “corrected entropy”: s = −R Σᵢⱼ Pᵢⱼ ln Cᵢ|ⱼ. Is that the correction you intended, or should it include coordination-dependent pair counting?

2. **NRTL comparison.** Should this be the independently normalized Boltzmann local-fraction construction, or the conventional NRTL excess-Gibbs model? If the latter, which interaction and nonrandomness parameters should I use?

3. **Contact-energy convention.** I take ε as the unlike energy per contact, with zero like-contact energies and h_form = (zε/2)(P_AB + P_BA). The reciprocal odds relation then has exp[−2ε/(RT)]. Does this match your intended energy/counting convention?

4. **Temperature calibration.** I have used z = 6 and ε/R = 100 K, giving a mean-field Tc of 300 K, and kept the same ε across all five models. I show normalization by each model’s own Tc separately. Is that the comparison you had in mind?

One substantive result is that the contact-energy/entropy terms and the thermodynamic h and s obtained by differentiating g differ when the contacts depend on temperature. I’ve included both in the plots and data. Should the contact probabilities stay fixed to the same closure when comparing the two entropies, or be re-minimized for each entropy?

Best,
Jaideep
