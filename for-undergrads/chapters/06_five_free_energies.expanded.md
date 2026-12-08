# 6. Assemble the five free energies: research Figure 2

We now have two ingredients: a contact-energy term and an entropy expression. Combining them produces five scalar functions of composition and temperature. A scalar function assigns one number to each homogeneous state. All equilibrium predictions in the report follow from comparing these numbers under conservation of material.

## Decode the model names

MF is mean field: random contacts with ideal-site entropy. R means reciprocal contacts, U means independently normalized local fractions, S means the single-site entropy −RL, and C means the conditional-neighbor entropy −RJ. The same letter R appearing by itself in a formula is the gas constant.

Equation E7

$$
F_{\rm MF}=zxy+rL
$$

$$
F_{\rm R-S}=zq+rL,\qquad F_{\rm R-C}=zq+rJ_R
$$

$$
F_{\rm U-S}=\frac{z}{2}(P^U_{AB}+P^U_{BA})+rL
$$

$$
F_{\rm U-C}=\frac{z}{2}(P^U_{AB}+P^U_{BA})+rJ_U
$$

Read each line as contact cost plus the dimensionless entropy contribution. Because L and J are negative or zero, the entropy contribution rL or rJ usually lowers F. The sign agrees with g = h − Ts. For reciprocal contacts, P_AB + P_BA = 2q, so the inserted energy is zεq.

| Model | Contact probabilities | Entropy inserted in the potential |
| MF | Independent random contacts x_i x_j | Ideal-site s_S |
| R-S | Reciprocal closure q(x,r) | Ideal-site s_S |
| R-C | Reciprocal closure q(x,r) | Conditional-neighbor s_C |
| U-S | Independently normalized C^U | Ideal-site s_S |
| U-C | Independently normalized C^U | Conditional-neighbor s_C |

The model is fully specified only when both columns are fixed. A contact rule alone does not determine the entire potential. Nor does the label C imply that thermodynamic consistency has already been established; Chapter 14 evaluates that issue directly.

## Work through one mean-field point

At equal composition the energy and entropy have particularly simple values:

Equation T11

$$
x=y=1/2:\quad h_{\rm MF}=\frac{z\epsilon}{4},\quad s_{\rm MF}=R\ln2
$$

$$
\frac{g_{\rm MF}}{\epsilon}=\frac{z}{4}-r\ln2
$$

$$
T=100\ {\rm K}:\quad F_{\rm MF}=1.5-\ln2=0.8068528194
$$

At T = 100 K, r = 1, so F_MF ≈ 0.806853. Multiply by ε to get g in J/mol of sites. At 300 K the same composition has r = 3 and F_MF = 1.5 − 3 ln 2, which is negative. Temperature has increased the magnitude of the favorable entropy contribution without changing the mean-field contact energy at that composition.

This calculation concerns the homogeneous state at x = 1/2. Even if its free energy is positive relative to pure endpoints, the actual equilibrium comparison still requires all possible phase combinations. Conversely, negative g does not by itself guarantee that a homogeneous state is stable against splitting into two mixed phases.

## Read the homogeneous curves first

> Reading task. On the 250 K panel, identify the MF curve and its equilibrium segment. Then compare it with the local-composition models. At this temperature MF is below its upper critical point, while the other four models are above theirs. The appearance of straight equilibrium segments follows that distinction.

![Research Figure 2: Homogeneous free energy and equilibrium convex envelopes](../figures/02_free_energy_and_convex_envelopes.png)

Research Figure 2. Solid: homogeneous g. Dashed: sampled globally convexified equilibrium g. Low-temperature censored gaps use the truncated numerical domain and are flagged in CSV. All functions share zero pure-component reference.

Figure 2 shows six temperatures with identical pure-component references. Start at 330 K, above every upper critical temperature in this comparison. Then move toward lower temperature and look for bends, multiple wells and straight equilibrium segments.

Solid lines give g for a uniform sample at the horizontal-axis composition. Dashed lines give the lower convex envelope: the lowest free energy accessible by allowing the material to split while keeping the same overall composition. A dashed straight segment joins two coexistence compositions. It is not an interpolation error or a third homogeneous free-energy model.
