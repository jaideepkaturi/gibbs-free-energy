# 1. Start with a mixture: what are we trying to predict?

Imagine a container holding two kinds of molecule, called A and B. They occupy equal amounts of space in this model. The container could contain one uniform mixture, or it could separate into regions with different compositions. Our question is: at a specified temperature and overall composition, which arrangement of material has the lowest free energy?

You do not need to know statistical mechanics to begin. You need the idea that energy can favor some arrangements, while the number of possible arrangements can favor others. Temperature controls the relative importance of those two influences. Later chapters introduce the mathematical tools that turn this idea into quantitative predictions.

## Composition describes amounts, not a picture

If there are N_A particles of A and N_B particles of B, the total number is N. The fraction of A is x. The fraction of B is y = 1 − x. A fraction of 0.4 means 40 percent A. It does not mean that every tiny region must contain exactly 40 percent A: local neighborhoods can fluctuate, and two equilibrium phases can have different compositions.

Equation T1

$$
g=h-Ts,\qquad \Delta g=\Delta h-T\Delta s\quad(T\ {\rm fixed})
$$

$$
x=\frac{N_A}{N_A+N_B},\qquad y=1-x,\qquad N=N_A+N_B
$$

The first line introduces g, h and s; we explain them below. In the second line, N_A and N_B count particles. The labels A and B could be exchanged without changing any physical assumption in this symmetric model.

![Schematic S1: Composition counts particles; arrangement counts possibilities](../schematics/S01_composition.png)

Schematic S1. Both sketches contain exactly 8 blue A sites and 12 orange B sites. Each has x = 8/20 = 0.4. Changing the arrangement changes contacts without changing the bulk composition. These are illustrative site drawings, not simulated configurations.

A homogeneous state has one macroscopic composition throughout the container. A two-phase state has two macroscopic regions: one at composition a, another at composition b. The entire sample still has a single overall composition, written x̄. We will use x for a composition at which a homogeneous curve is evaluated and x̄ when emphasizing the composition of the whole sample.

## The competition g = h − Ts

Here g is the molar mixing free energy, h is the molar mixing enthalpy, and s is the molar mixing entropy. The word mixing matters. Pure A and pure B define the zero reference. Negative g means the specified state is below that reference, not that the material has negative absolute energy.

Enthalpy h measures the energy cost in the pressure-independent, incompressible model used here. Unlike A–B contacts cost energy; like contacts are assigned zero contact energy. The model therefore tends to reduce unlike neighbors. Entropy s measures how many microscopic arrangements are represented by a macroscopic description. Many arrangements can favor mixing even when unlike contacts cost energy.

At fixed temperature T, the equilibrium state minimizes g while obeying conservation of A and B. Increasing T gives the entropy term a larger weight. This is a competition between model terms, not a guarantee that every possible model must have a simple one-gap phase diagram.

## Units are part of the model

Temperature is in kelvin. The lower-case quantities g and h are measured in joules per mole of sites, and s in joules per mole of sites per kelvin. A mole of sites means an Avogadro number of occupied positions. Multiplying T by s gives the same units as h, which makes h − Ts meaningful.

> Check your understanding. A sample has 8 A particles and 12 B particles. What are x and y? Can rearranging those particles change x? Answer: x = 0.4 and y = 0.6. Rearrangement leaves both fractions unchanged, although it can change the neighbors and the energy.

## How this guide matches the research report

The model definitions, numerical data, 14 research figures and notation match the Eric report. Research figures keep their numbers 1–14. Their equations carry labels E1–E30, with E meaning the corresponding equation group in the Eric report. Additional teaching steps carry labels T1, T2 and so on. Schematics S1–S8 are teaching aids; when a schematic contains an actual calculation, its model and parameters are stated.

The guide develops the selected five free-energy functions. It does not assume they are a unique description of every binary mixture. In particular, the independently normalized contact rule and the conditional-neighbor entropy have specific mathematical meanings that we will state explicitly before using them.
