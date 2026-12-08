# 9. Solve the mean-field benchmark by hand

The mean-field model is simple enough to derive its main phase relations analytically. This gives a reliable reference before we trust more complicated numerical curves. We use the same derivative notation as the report and show where each equation comes from.

## First derivative: the slope of F

Start from F_MF = zxy + rL. At fixed r, the derivative of xy = x(1 − x) is 1 − 2x. Chapter 2 gave L_x = ln(x/y). Adding those derivatives gives F_x. Differentiate again using L_xx = 1/(xy) to obtain F_xx.

!E mf

The spinodal is where F_xx = 0. Solving −2z + r/(xy) = 0 gives r_sp = 2zxy. Notice that multiplying F by positive ε changes the scale of derivatives but not where they are zero, so we can use F rather than g to locate these events.

## Symmetry simplifies the outer coexistence pair

For a symmetric outer pair a and 1 − a, F(a) = F(1 − a). The line connecting the endpoints is horizontal. Therefore F_x(a) = 0. Solving the first derivative equation for r gives the binodal formula in E12. This is a special simplification, not a rule for every gap in a symmetric model.

At x = 0.1, z(1 − 2x) = 4.8 and ln[(1 − x)/x] = ln 9. Thus r_bin = 4.8/ln 9 ≈ 2.18457414. With ε/R = 100 K, T_bin ≈ 218.457414 K. The spinodal at that same composition is r_sp = 12 × 0.09 = 1.08, or 108 K. Their difference illustrates that global coexistence and local instability occur at different temperatures for the same composition.

## Derive the critical temperature

By symmetry, the centered candidate has x = y = 1/2. Substitute xy = 1/4 into the curvature condition. Then verify the third- and fourth-derivative tests rather than stopping at zero curvature:

!D mfcritical

For z = 6, r_c = 3 and T_c = 300 K. The fourth derivative is positive at this point. The globally supported MF coexistence endpoints merge there, so it is an ordinary critical point. Below it the center curvature is negative; above it the MF curve is convex throughout the composition domain.

The final line gives the MF spinodal endpoints at r = 2, corresponding to 200 K. They are approximately 0.211325 and 0.788675. The coexistence endpoints at that temperature are farther apart, approximately 0.070720 and 0.929280, as shown in Schematic S5. The two pairs serve different purposes.

## An independent thermodynamic checkpoint

!E benchmarks

The second and third lines give the homogeneous MF values at x = 1/2 and 300 K. Compute h − Ts with the numbers provided and you recover g ≈ −481.7745038 J/mol. Units matter: s is per kelvin, so multiply it by 300 K before subtracting.

This is a particularly useful check because no local-contact derivative is needed in MF: h_form has no temperature dependence at fixed composition and the ideal-site entropy depends on composition only. The formula components and thermodynamic derivatives coincide for this model. The later local-composition models require more care.

> Try it. Increase ε/R from 100 K to 200 K while keeping z = 6. What happens to the MF critical temperature? It becomes 600 K, since r_c stays equal to three. In Chapters 11–12 we show that the same type of scaling applies to every defined model, not only MF.
