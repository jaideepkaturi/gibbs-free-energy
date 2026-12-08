# Theory archive and current equation set

The independently checked handoff derivations below are preserved as the general theory and convention audit. The implemented five-model equations and their current numerical results are defined by **WORKING_MODEL_DEFINITIONS.md (WM-1)** and the research report. Earlier unresolved labels now have user-authorized working interpretations, not newly confirmed source meanings. Keep the original benchmark problem and its energy convention distinct from the WM-1 default calibration.

# Theory, derivations and correction register

All results below are DERIVED RESULTS under the stated conventions, unless labeled otherwise. They are mathematical validation cases and conditional interpretations. They do not resolve the source's unapproved model definitions. No external research is used.

## 1. Canonical binary notation and constraints
Let x=x_A, 1-x=x_B, with 0<x<1. Define C_{i|j} as neighbor i conditioned on center j, and oriented contact probability P_ij=x_j C_{i|j}. Then column sums of C equal one; P must have both marginals x_i, and physical undirected contacts require P_ij=P_ji. These are distinct requirements for a general C.

A reciprocal binary contact matrix has one degree of freedom:

    P_AA=x-q, P_AB=P_BA=q, P_BB=1-x-q
    0 <= q <= min(x,1-x)
    C_A|A=1-q/x, C_B|A=q/x
    C_A|B=q/(1-x), C_B|B=1-q/(1-x).

At random mixing q=x(1-x) and C_{i|j}=x_i. q is an oriented cross-contact fraction; total unlike oriented weight is 2q. Every factor of two in energy must be reconciled with this definition.

## 2. Renormalized local weighting: a restricted reciprocity proof
Suppose W_ij=W_ji>0, a_i>0, d_j=sum_k W_kj a_k and C_{i|j}=W_ij a_i/d_j. If x is the normalized stationary distribution satisfying Cx=x, define m_j=a_j d_j. Then

    m_j C_{i|j}=a_i a_j W_ij=m_i C_{j|i}.

Summing over j shows Cm=m. Strict positivity gives a unique normalized stationary distribution, so x_j=m_j/sum_l m_l. Therefore x_j C_{i|j}=x_i C_{j|i}: reciprocity follows for any finite number of components within this class. This strengthens the restricted numerical observation on source p. 16. It does not say arbitrary normalized balanced contact matrices are reciprocal. Zero kernels, disconnected supports, asymmetric kernels and absent components need separate analysis.

The scale of a is a gauge: multiplying every a_i by the same positive constant leaves C unchanged. An implementation can normalize a after each update. The source's multiplicative iteration is a proposed algorithm; positivity and the proof above do not prove convergence of that particular iteration.

## 3. Conditional binary contact benchmark
For this section ONLY choose a dimensionless homogeneous potential

    f(x,q;t)=w q + (t/2) sum_ij P_ij ln P_ij,

at fixed x, with like-contact energies zero, unlike energy w>0, and t=k_B T in the same per-contact energy units as w. This normalization corresponds to half the oriented contact energy and half the pair logarithm. Terms depending only on x do not affect its q stationarity. They DO affect phase equilibria, so this equation is not a complete approved mixture model.

At fixed x,

    d/dq sum P ln P = ln[q^2/((x-q)(1-x-q))]
    df/dq = w + (t/2) ln[q^2/((x-q)(1-x-q))].

Thus with K=exp(2w/t),

    (K-1)q^2 + q - x(1-x)=0
    q=2x(1-x)/[1+sqrt(1+4(K-1)x(1-x))].

The rationalized root avoids cancellation near K=1 and at small x. At w=0 it gives q=x(1-x). At x=1/2, q=1/[2(1+exp(w/t))]. At fixed finite w/t and x→0, q/x→1, while C_A|A→0. Strong-interaction and dilute limits need not commute. Under very large w/t evaluate in logarithmic/scaled form to avoid exponent overflow.

**Convention warning:** do not copy exp(2w/t) into the source equation on pp. 7–8 until its entropy normalization, definition of E, and Delta have been reconciled. A factor-of-two disagreement may reflect distinct counting, not a harmless numerical error.

## 4. Entropy: distinguish three different objects
Set L=sum_i x_i ln x_i and B=sum_ij P_ij ln P_ij. Conditional entropy per mole in the source's notation is

    s_cond/R = -(B-L) = -sum_ij P_ij ln C_{i|j}.

At random mixing B=2L, giving s_cond=-R L. For reciprocal contacts with correct marginals, define mutual information

    I=sum_ij P_ij ln[P_ij/(x_i x_j)] = B-2L >= 0.

Hence s_cond=s_ideal-R I. A separate pair-counting candidate, often motivated by counting z/2 pairs per site and correcting repeated sites, would be

    s_pair/R = -(z/2)B+(z-1)L = -L-(z/2)I.

This last formula is an explicitly labeled INTERPRETATION for discussion, not a recovered definition of Eric's “corrected entropy” and not authorization to implement it as his theory. Its validity depends on the actual counting approximation. Neither name establishes that it is the requested correction. Note s_cond equals this candidate at z=2, not for arbitrary z.

These identities expose double counting: adding ideal entropy to a total conditional expression generally counts the ideal term twice. At q=x(1-x), every approved variant must have its intended ideal limit explicitly checked.

## 5. Thermodynamic consistency and temperature dependence
For a homogeneous molar Gibbs mixing free energy g(x,T) at fixed pressure,

    s=-(partial g/partial T)_x,p
    h=g+Ts=g-T g_T
    mu_A=g+(1-x)g_x
    mu_B=g-x g_x.

For Helmholtz use the corresponding fixed-volume derivatives and internal energy rather than relabeling h. Pure-reference additions affine in x do not move coexistence at fixed T, but their T dependence changes h and s. Keep references identical across comparisons.

If a model is written g=h_c(x,T)-T s_c(x,T), then

    -g_T=s_c+T(s_c)_T-(h_c)_T.

Consequently contact-weighted h_c and combinatorial s_c are not automatically the thermodynamic enthalpy and entropy. Equality requires cancellation of the extra terms. If internal contacts q(T,x) minimize the SAME g and lie in a differentiable interior branch, g_q=0 permits the envelope theorem for first derivatives. If contacts instead come from a different weighting rule, include g_q q_T and g_q q_x. For second derivatives, internal response generally re-enters even in a variational model.

For a dimensionless representation g=RT f(x,T), use

    h=-R T^2 f_T,
    s=-R[f+T f_T].

Do not treat temperature-dependent NRTL parameters or local fractions as constants while differentiating. A “corrected entropy” variant that changes g but reuses contacts from the previous potential may cease to be variational; quantify that rather than assuming consistency.

## 6. Equilibrium, stability and slopes
For any twice differentiable binary homogeneous g, spinodal points satisfy g_xx=0. Stable homogeneous regions require local convexity, but global stability requires comparison with the convex envelope. Coexistence endpoints a<b satisfy

    g_x(a)=g_x(b)=[g(b)-g(a)]/(b-a).

The tangent must lie below g over the full composition domain. For an exactly symmetric free energy with an ordinary symmetric coexistence pair b=1-a, the tangent slope is zero, so g_x(a)=0. This simplification is not a substitute for checking the global envelope.

An ordinary critical point satisfies g_xx=g_xxx=0 with positive g_xxxx and appropriate nondegeneracy/temperature dependence. Multiple or degenerate critical points require further analysis. Symmetry makes g_xxx(1/2)=0 but does not alone prove a critical point exists there.

For overall composition xbar in (a,b), lambda=(b-xbar)/(b-a) is the A-poor phase fraction and g_eq=lambda g(a)+(1-lambda)g(b). Apply the lever rule to thermodynamically consistent h and s at the same endpoints. Do not substitute homogeneous g(xbar) below the binodal.

For logit u=ln[x/(1-x)], dx/du=x(1-x), so dT/du=x(1-x)dT/dx. State which slope is plotted. On a smooth symmetric binodal given by g_x(x,T)=0, dT/dx=-g_xx/g_xT when the denominator is nonzero; handle the critical limit separately.

## 7. Independent regular-solution validation model
This section specifies a complete TEST model, not Eric's approved model. Use constant Omega>0 and

    g=RT[x ln x+(1-x)ln(1-x)] + Omega x(1-x).

Then

    g_x=RT ln[x/(1-x)]+Omega(1-2x)
    g_xx=RT/[x(1-x)]-2Omega
    Tc=Omega/(2R), x_c=1/2
    T_spinodal/Tc=4x(1-x)
    T_binodal/Tc=2(1-2x)/ln[(1-x)/x], 0<x<1/2.

The critical binodal limit is 1, obtained analytically rather than evaluating 0/0. With m=1-2x and r=T/Tc, coexistence satisfies atanh(m)=m/r; near criticality m^2≈3(1-r). The dilute binodal limit is r≈2/ln(1/x), approaching zero logarithmically. Spinodal and binodal therefore have different dilute asymptotics. At x=0.1, r_binodal=1.6/ln(9)≈0.7281913813, while r_spinodal=0.36.

For the test calibration Tc=300 K, use R=8.31446261815324 J mol^-1 K^-1, Omega=4988.677570891944 J/mol. At x=1/2 and T=300 K,

    g=-R*300*ln(2)+Omega/4 ≈ -481.774503770 J/mol
    h=Omega/4 ≈1247.169392723 J/mol
    s=R ln(2)≈5.763146321644 J mol^-1 K^-1.

Machine-computed values in benchmarks.json take precedence over rounded display values here. This calibration concerns Omega, not an assumed equality Omega=epsilon. If Omega=z epsilon or another relation is intended, it must be specified first.

## 8. Temperature scaling is conditional
If all energies share a single constant scale epsilon, all other parameters are dimensionless and independent of T, and g=epsilon F(x,kBT/epsilon), phase boundaries collapse in kBT/epsilon. If Tc=(epsilon/kB) c for fixed c, they also collapse in (T-Tc)/Tc. Temperature-dependent parameters, extra energy scales or changes of entropy convention can invalidate a common collapse. This is a testable condition, not an unconditional conclusion from the email. Different models can have different c.

## 9. Correction and non-propagation register
The unavailable prior assistant replies cannot be audited line by line. Use these independently established corrections wherever earlier calculations conflict:

| Potential error | Correct treatment |
|---|---|
| Confusing local normalization with reciprocal contacts | Check both marginals and reciprocity; use restricted proof only with its hypotheses |
| Declaring an arbitrary entropy modification thermodynamic | Check temperature derivatives and internal stationarity |
| Conflating Wilson/local fractions with full NRTL | Require a complete named free-energy definition |
| Dropping a factor of two in q or energy | Declare oriented vs undirected pair counting and exponent convention |
| Choosing the wrong quadratic root or subtracting nearly equal numbers | Use bounded physical root and rationalized/log form |
| Using spinodal as coexistence | Use common tangents and global support checks |
| Treating T/epsilon as dimensionless for energy-valued epsilon | Use kBT/epsilon or RT/epsilon, according to basis |
| Assuming reduced-temperature collapse | Verify single-energy-scale hypotheses |
| Assuming source iteration always converges | Require residual/convergence tests and fallback solver |
| Asserting prior numerical predictions without inputs | Use the explicit independent benchmarks; recover original inputs before model claims |
