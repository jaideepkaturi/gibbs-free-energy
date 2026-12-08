# 15. How quickly does a coexistence composition move? Research Figure 10

A phase boundary tells us a coexistence composition at each temperature. Its slope tells us how sensitively that composition responds to temperature. This is useful in the dilute wings and near changes in phase topology, where a small visual displacement can represent a large relative concentration change.

This chapter is a calculus bridge. First understand the picture: the common tangent and both of its contact points move together as temperature changes. Then follow the algebra in four steps.

## Step 1: name the common tangent slope

Write σ for the slope of the supporting line to F, computed from its two endpoints. It depends on r. At both endpoints the derivative F_x equals σ. Remember that σ is not entropy; entropy remains s.

## Step 2: differentiate an endpoint condition

The left endpoint a itself depends on r. Therefore differentiating F_x(a(r),r) has two terms: the change caused by moving along composition, F_xx a_r, and the explicit reduced-temperature change, F_xr. The same applies to the right endpoint.

## Step 3: differentiate the secant relation

The secant numerator changes because F changes with r at each endpoint and because the endpoints move. Differentiating the equivalent product σ(b − a) gives matching motion terms. They cancel because the endpoint derivatives already equal σ.

Equation T20

$$
F_x(a,r)=\sigma(r),\qquad F_x(b,r)=\sigma(r)
$$

$$
F_{xx}(a,r)a_r+F_{xr}(a,r)=\sigma_r
$$

$$
\frac{d}{dr}[F(b,r)-F(a,r)]=F_r(b,r)-F_r(a,r)+\sigma(b_r-a_r)
$$

$$
\frac{d}{dr}[\sigma(b-a)]=\sigma_r(b-a)+\sigma(b_r-a_r)
$$

The first two lines encode Steps 1–2. The last two show the two sides of Step 3 before cancellation. Subtract the identical σ(b_r − a_r) contribution and divide by b − a. The result is σ_r = [F_r(b) − F_r(a)]/(b − a).

## Step 4: solve and choose a plotting coordinate

Equation E19

$$
\sigma=\frac{F(b,r)-F(a,r)}{b-a},\qquad\sigma_r=\frac{F_r(b,r)-F_r(a,r)}{b-a}
$$

$$
\frac{da}{dr}=\frac{\sigma_r-F_{xr}(a,r)}{F_{xx}(a,r)},\qquad\frac{db}{dr}=\frac{\sigma_r-F_{xr}(b,r)}{F_{xx}(b,r)}
$$

$$
\frac{dT}{dx}=\frac{\epsilon/R}{dx/dr},\qquad u=\ln\frac{x}{1-x},\qquad\frac{dT}{du}=x(1-x)\frac{dT}{dx}
$$

The second line solves the differentiated endpoint equations for da/dr and db/dr. The third converts reduced temperature to T and then changes composition coordinates from x to u. At fixed ε, dT/dr = ε/R, so dT/dx is that factor divided by dx/dr.

Here a and b are coexistence endpoints. The symbol b in these formulas does not mean inverse reduced temperature. The endpoints belong to one smooth branch pair; an event at which branches merge or split needs separate treatment.

![Research Figure 10: Coexistence slopes across composition regimes](../figures/10_binodal_slopes.png)

Research Figure 10. Slopes come from differentiating both common-tangent equations: s_r=ΔF_r/Δx, dx/dr=(s_r−F_xr)/F_xx. Values at exact critical/triple events are excluded; each smooth branch is treated separately. Right view is limited to ±150 K for readable central structure; full data are in CSV.

## How to interpret the two panels

The composition derivative dT/dx can be very large near a dilute boundary. Multiplying by x(1 − x) gives dT/du, which expresses the same boundary motion per unit change in logit rather than per unit change in mole fraction. The right panel limits its displayed range to ±150 K so central structure is readable; the CSV supplies the full values.

Near a critical point, F_xx at the coalescing endpoint goes to zero. The smooth-branch expression can become singular or require a limit; evaluating it blindly exactly at that event is inappropriate. Three-phase degeneracy also changes branch identity. The reported smooth-branch comparison excludes those exact events.

The numerical mixed derivative F_xr is evaluated with a fourth-order centered stencil and checked against an independent differentiation route. Chapter 22 derives the stencil and explains what the convergence tests establish.

> Qualitative exercise. If the A-poor coexistence composition increases as temperature rises, da/dr is positive and dT/da is positive. The mirrored A-rich endpoint moves in the opposite direction for a symmetric outer pair. A negative right-branch slope is therefore not automatically a numerical failure.
