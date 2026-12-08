# 7. Why a straight line can beat a homogeneous mixture

Suppose a sample can divide into two regions at compositions a and b. Let λ be the fraction of sites, or equivalently the fraction of moles of sites, in the phase at a. The other fraction is 1 − λ. We neglect the interfacial free energy per mole in the macroscopic limit; the calculation predicts bulk phase equilibrium, not droplet size or nucleation barriers.

## Conservation gives the lever rule

Count the A in both phases. The phase at a contributes λa to the overall A fraction, and the phase at b contributes (1 − λ)b. Solving for λ gives:

!D leverderive

The last line is a simple numerical example. With a = 0.1, b = 0.9 and overall x̄ = 0.3, three quarters of the material must be in the A-poor phase. Check: 0.75 × 0.1 + 0.25 × 0.9 = 0.3. These are illustrative endpoints, not a claim about a particular calculated temperature.

The free energy of the two-phase sample is the same weighted average of endpoint free energies. As x̄ moves between a and b, λ changes linearly. That is why the free energy of this family of two-phase samples is a straight line connecting the two endpoints on a g-versus-composition plot.

!S S05_common_tangent

## Which line is the equilibrium line?

Any two endpoints define a line and a physically admissible phase average between them. But equilibrium selects the lowest free energy at each conserved overall composition. The lower convex envelope is the bottom boundary of all such admissible homogeneous states and phase combinations.

For a smooth supporting line, its slope must match the free-energy slope at both contact points. If one slope differed, moving that endpoint slightly would produce a lower line. The equal-slope condition and the slope of a line through two points give the common-tangent equations:

!E equilibrium

The first line makes the tangent common. The second makes it globally supporting: the line cannot cut above g anywhere in the composition domain. Solving the equal-slope equations alone can produce a local or spurious tangent. The support inequality excludes those cases.

## Why “global” matters

A curve can have more than two wells. In that case the lower envelope may contain several straight segments separated by stable curved pieces. A symmetric model can have a gap on each side of x = 1/2, with a stable middle region. Symmetry mirrors such gaps; it does not force every gap to connect a with 1 − a.

This is why the numerical engine keeps all detected intervals. It first finds the lower convex hull of a sampled curve, then refines its candidate supporting endpoints. The figures do not impose one broad coexistence region in advance.

## A physical meaning for tangent intercepts

Chemical potential describes how the total free energy changes when a small amount of one component is added. It is the free-energy cost per mole for that addition, with the other amount, temperature and pressure held fixed. For mixing contributions, write total mixing free energy as G = n g(x), where n_A and n_B are amounts in moles, not particle counts.

!D muderive

Use the product rule on G and the two composition derivatives shown above. This gives the chemical-potential formulas in the report:

!E chemical

A tangent to g at x can be written as a line whose value at composition zero is μ_B and whose value at one is μ_A. A common tangent therefore gives equality of both chemical potentials in the two phases. Geometry and the condition of no free-energy gain from exchanging A or B are the same equilibrium statement.

> Checkpoint. Does the overall composition have to equal a coexistence endpoint? No. The endpoints describe the compositions inside the two phases. The overall composition sets their amounts through λ. Confusing composition with amount is one of the most common obstacles to reading a phase diagram.
