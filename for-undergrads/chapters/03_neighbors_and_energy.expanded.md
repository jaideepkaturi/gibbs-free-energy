# 3. From particles to contacts: where the energy comes from

We replace a detailed liquid structure by a simple set of occupied sites. Every site has z neighbors. This is a modeling description of local contacts, not a claim that the molecules are frozen in place. Equal molecular sizes and complete occupancy remove volume and size differences from the comparison.

## Why the factor z/2 appears

Suppose N sites each list their z neighbors. That produces Nz entries. But each physical bond appears twice: once when its first endpoint is the center and once when its second endpoint is the center. The number of undirected bonds is therefore Nz/2.

![Schematic S2: Why contact energy contains z/2](../schematics/S02_bond_counting.png)

Schematic S2. Counting z neighbors from each of N sites gives Nz directed contact observations. Every undirected physical bond is encountered twice, so there are Nz/2 bonds. The local cartoon uses four drawn neighbors only for visibility; it does not change the calculation parameter z = 6.

The total unlike-directed-contact fraction is P_AB + P_BA. Multiplying the number of bonds per site, z/2, by that fraction and by the molar energy ε gives the inserted contact-energy term. We call it h_form because it is the energy formula used to construct the potential. Later we will compare it with the thermodynamic enthalpy obtained by differentiating that potential.

Equation T5

$$
N_{\rm bonds}=\frac{Nz}{2},\qquad h_{\rm form}=\frac{z\epsilon}{2}(P_{AB}+P_{BA})
$$

$$
P^{\rm MF}_{AB}=P^{\rm MF}_{BA}=xy,\qquad h_{\rm MF}=z\epsilon xy
$$

In mean field, the neighbor identity is independent of the center. The chance of center B and neighbor A is yx, and the reversed event is xy. Inserting both gives h_MF = zεxy. This factor is easily miscounted: the two oriented unlike events and the division by two both matter.

## The common calibration

Equation E2

$$
z=6,\quad \frac{\epsilon}{R}=100\ {\rm K},\quad \epsilon=831.446261815324\ {\rm J\ mol^{-1}}
$$

$$
\Omega=z\epsilon,\qquad T_{c,{\rm MF}}=\frac{z\epsilon}{2R}=300\ {\rm K}
$$

The default z = 6 is an illustrative coordination choice. The positive ε/R = 100 K means ε = 831.446261815324 J per mole of contacts. With these parameters, the mean-field upper critical temperature is 300 K; Chapter 9 derives that result. The symbol Ω = zε is the total mean-field interaction coefficient, not the single-contact energy.

All five models use this same ε and z in the initial comparison. A difference between their curves therefore cannot be attributed to fitting each model with a different energy scale. The later energy scan deliberately changes ε while keeping the other definitions fixed.

## A numerical energy check

At x = 1/2, random contacts give xy = 1/4. Thus h_MF = 6 × ε/4 = 1.5ε, or 1247.1693927 J/mol of sites. The chance that an oriented contact is unlike is 2xy = 1/2. Multiplying that probability by three bonds per site gives the same result.

At x = 0 or 1 there are no unlike contacts, so the mixing contact energy is zero. The function xy is symmetric under exchange of A and B and reaches its maximum at x = 1/2. Thus this contact-energy term alone favors pure endpoints. Entropy supplies the competing tendency toward mixing.

> Checkpoint. If z doubles at fixed x and ε in the MF contact-energy expression, h_MF doubles. If ε doubles, h_MF also doubles. This simple statement concerns the energy formula; changing z can have more complicated consequences once phase equilibrium and temperature-dependent local contacts are involved.
