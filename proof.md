# What can a circular cascade resolve?

## Nuclear charge profiles with the same rms radius

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
New question and supporting results for review.

A negative particle bound to a spherical charge sees the same Coulomb field outside the source regardless of its radial distribution. Can the faint penetration of successively higher circular states determine the charge profile inside? If so, which changes are hardest to detect?

We use a one-body Schrödinger model and only the successive transition energies of the radial ground states, one per angular momentum. The data need not include a binding energy. Neither a fitted density family nor a prescribed number of shells is assumed.

**Results for review.** Exact lines determine the distribution. At absolute error $\varepsilon$ in each line, write
$$
 L=\log(1/\varepsilon),\qquad N=L/\log L .
$$
The largest hidden mean radial displacement lies between $c/N$ and $C/N^{2/3}$ for small errors. **Is the first rate sharp?** All constants are independent of the profiles. We give the proofs, including the treatment of a possible central point charge.

At one finite precision, two profiles need over $4.07\%$ of the support radius in mean radial transport, although all corresponding lines differ by less than $10^{-9}$ in the specified units. Rational certificates cover the low levels and an analytic estimate covers the entire tail.

\newpage

# Question and normalization

Set the charge support bound to one Coulomb Bohr radius and use the associated Rydberg energy. A radial law $\mu$ gives the charge fraction at each radius; an atom at $s>0$ is spread uniformly on that sphere. Use
$$
 \mathcal P=\left\{\mu\ \text{probability on }[0,1]:
                  \int s^2\,d\mu(s)=3/5\right\},
 \qquad V_\mu(r)=-2\int\frac{d\mu(s)}{\max(r,s)} .
$$
For $n=1,2,\ldots$, let $E_n(\mu)$ be the **lowest** eigenvalue of
$$
 -\partial_r^2+\frac{n(n-1)}{r^2}+V_\mu(r)
$$
on $L^2(0,\infty;dr)$ with the Friedrichs boundary condition. Write $d_n=E_{n+1}-E_n$. For $\mu,\nu\in\mathcal P$, set
$$
 W=\int_0^1|\mu([0,r])-\nu([0,r])|\,dr,\qquad
 D=\sup_{n\ge1}|d_n(\mu)-d_n(\nu)|.
$$
Let $\omega(\varepsilon)$ be the supremum of $W$ subject to $D\le\varepsilon$.

**Prove or disprove:** some finite $C$ gives
$$
       \omega(\varepsilon)\le C\frac{\log\log(1/\varepsilon)}
                                         {\log(1/\varepsilon)}
$$
for all sufficiently small positive $\varepsilon$. A negative answer requires unbounded $N W$ along admissible pairs at errors tending to zero. No sharp constant is requested.

\newpage

# Relation to spectroscopy

The sequence begins with the analogues of $2p\to1s$, $3d\to2p$, $4f\to3d$. By a circular state we mean maximum orbital angular momentum at the corresponding point-Coulomb principal number, continued as the lowest radial state of that angular sector. The energy increases strictly by centrifugal comparison; there is no assignment by a nearly degenerate multiplet.

Saito et al. measured palladium muonic X-rays up to the $4f$ to $3d$ transitions and discuss the value of the $3d$ to $2p$ lines for nuclear shape information. Xie, Li and Liang tested recovery of several moments for lead in a Fourier–Bessel benchmark. See the sources at the end.

Here one asks for a worst-case guarantee even with the rms radius separately known. The second moment is that of the uniform unit ball. $W$ is the one-dimensional transport distance, also the mean travel under quantile matching. Coupling the angles identically realizes this distance in three dimensions; Euclidean displacement cannot be less than the change in radius.

## Deliberate idealizations

This scaling fixes how far low states penetrate. There is no spin, radiation correction, nuclear dynamics, finite lifetime, background line blending or experimental cut on $n$. The source class is a weak closure type of model allowing shells, not a claim that nuclei are point masses or sharp shells. The error is pairwise and absolute in the original line energies; relative errors in tiny finite-size shifts would be quite different. The finite example is not an uncertainty estimate for an isotope.

\newpage

# Penetration of the core

For every probability law, $-2/r\le V_\mu\le0$, with equality to $-2/r$ for $r\ge1$. The forms are closed and bounded below on $H^1_0(0,\infty)$ by Hardy's inequality and the infinitesimal form bound of $1/r$. The bottom is negative and isolated: the tail gives negative trial energies on disjoint distant intervals, and the essential threshold is zero by interval bracketing and decay. The ground state in each sector is simple and positive by the one-dimensional oscillation theorem.

For the point source the ground radial function is proportional to
$$
    r^n e^{-r/n},\qquad
    I_n=\int_0^\infty r^{2n} e^{-2r/n}dr=(2n)!(n/2)^{2n+1}.
$$
Its energy is $-1/n^2$. The normalized first excitation in that sector is not needed, only its energy $-1/(n+1)^2$. For instance, substituting
$$
    r^n e^{-r/(n+1)}(1-r/[n(n+1)])
$$
gives this value and exactly one interior node. Thus the second spectral point in the extended-source problem is at least $-1/(n+1)^2$.

Write $\delta_n=E_n+1/n^2\ge0$. Use the point ground state in the extended potential. A shell at $s$ contributes only for $r<s$; dropping the exponential gives
$$
   \delta_n\le \frac2{I_n}\int\!\int_0^s
    (1/r-1/s)r^{2n}\,dr\,d\mu(s)
       =\frac{\int s^{2n}d\mu(s)}{n(2n+1)I_n},
$$
with zero contribution at the origin.

\newpage

# How many levels are informative?

For the prescribed second moment use the decreasing majorant
$$
 B_n=\frac{3}{5n(2n+1)I_n},\qquad 0\le\delta_n\le B_n.
$$
Indeed $s^{2n}\le s^2$ and $I_{n+1}/I_n$ is larger than $(2n+2)(2n+1)((n+1)/2)^2$. In particular
$$
              \log B_n=-4n\log n+O(n).
$$
This coefficient four matters later. Two profiles have level difference at most $B_n$, not twice that, by the one-sided shift.

Use $\Delta$ for first profile minus second. For $D\le\varepsilon$ and $1\le n\le M$,
$$
 |\Delta E_n|\le|\Delta E_{M+1}|+
                 \sum_{j=n}^M|\Delta d_j|
             \le B_{M+1}+M\varepsilon .
$$
Take $M=\lceil N\rceil$, where $N=L/\log L$ as on page 1. Then $M\log M\sim L$, so the last bound is at most $2M\varepsilon$ for sufficiently large $L$.

Conversely, exact agreement through level $M$ ensures
$$
                  D\le B_{M+1}+B_{M+2}.
$$
This includes the crossing line with lower level $M$. Thus $O(N)$ exact scalar matches suffice for the lower bound. The challenge for the upper bound is to use a suitable fraction of that many *inexact* measurements. The conversion above does not sum infinitely many error bounds.

\newpage

# A lower bound with volume densities

Fix $M$. Start with radial density $3s^2$ relative to $ds$. On $[1/2,1]$ add or subtract $\sigma/2$ with $\sigma$ piecewise $\pm1$. Both laws are nonnegative even before imposing total mass. We can force
$$
 \int_{1/2}^1\sigma\,ds=\int_{1/2}^1s^2\sigma\,ds=0,
 \qquad \Delta E_1=\cdots=\Delta E_M=0
$$
with at most $M+3$ intervals.

Indeed use $z$ on the unit sphere in $\mathbb R^{M+3}$. Give successive pieces lengths $z_i^2/2$ and signs $\operatorname{sgn}z_i$, ignoring zero lengths. Take the two integrals and $M$ energy differences as coordinates of an odd map to $\mathbb R^{M+2}$. Off the constraint set simply use the same potential formula with the true positive mass, without renormalizing.

The sign function varies continuously in $L^1$ as a function of $z$. All varying mass is away from zero, so potentials vary uniformly in their differences, and ground energies are continuous by the variational principle. The Borsuk–Ulam theorem supplies a zero.

The cumulative difference is affine with slope of modulus one on each piece. Even allowing an arbitrary intercept, its absolute integral over length $\ell$ is at least $\ell^2/4$. Hence
$$
                  W\ge\frac1{16(M+3)} .
$$
Page 5 now gives $\omega(\varepsilon)\ge c/N$. The argument does not posit that any nonlinear energy is a linear charge moment.

\newpage

# Strategy for the upper bound

Set
$$
 h=V_\mu-V_\nu,\quad H=rh,\quad \sigma=\mu-\nu .
$$
Now $\sigma$ denotes a signed measure. The following identities hold almost everywhere or as distributions on $r>0$:
$$
 H=-2\int\min(1,r/s)\,d\sigma(s),\quad
 H''=\frac{2}{r}\sigma,\quad rH'-H=2\sigma([0,r]).
$$
The central mass contributes a constant in $H$. We have $H(1)=0$, $|H|\le4$, $\int|H'|\le4$, and $\int r\,d|H''|\le4$, including the outer jump in derivative if present. All functions are continued by zero above one.

## Three reductions

First replace the two ground energies **inside the core only** by $-1/n^2$ in the regular solutions. A controlled error remains. A multiplicative integral transform then makes all these auxiliary tests powers of a common radial variable.

Next apply a polynomial filter. It suppresses low orders for which the replacement errors are not negligible, while retaining enough spatial resolution outside a central interval of length $O(N^{-2/3})$.

Finally recover $r^2H$ on that outer region using the triangular structure of the transform. One derivative costs less than a full power of the resolution because $rH''$ is a finite measure. The resulting bound on $W$ tends to zero even with atoms; it also proves uniqueness at zero error.

\newpage

# Fixing the normalization near zero

For a potential $V$ of either law let $u(r;E)=r^n w(r;E)$ be the regular solution with $w(0;E)=1$. The equation gives
$$
  w(r;E)=1+\int_0^r dt\int_0^t (s/t)^{2n}
                 (V(s)-E)w(s;E)\,ds .
$$
Indeed the derivative equation is $(r^{2n}w')'=r^{2n}(V-E)w$. For $-1/n^2\le E\le0$ the absolute inner kernel integrated in $s$ is bounded by $1/n+t/[n^2(2n+1)]$. Successive integration gives a unique solution on compact intervals with $w=1+O(r)$ at zero. The second independent solution, by reduction of order, has leading behavior proportional to $r^{1-n}$, excluded by the form domain also at $n=1$.

Gronwall's inequality on $[0,1]$ gives absolute constants
$$
  \sup |w(\cdot;E)|\le C,\qquad
  \sup |w(\cdot;E)-w(\cdot;F)|\le C|E-F| .
$$
For the second bound subtract the equations; the forcing from $E-F$ is bounded by $C|E-F|$ there. At $E_n$ this is the ground solution, positive on the entire half-line. Its norm is not one.

\newpage

# The cost of undoing penetration

For all large $n$, $E_n\le-1/(2n^2)$ by page 5. Up to $R=8n^2$ the same integral estimate gives
$$
          |w(r;E_n)|\le\exp\!\left(r/n+
                \frac{r^2}{2n^2(2n+1)}\right)\le e^{24n}.
$$
Thereafter $u''\ge u/(4n^2)$, since $V\ge-2/r$. The decaying positive ground solution is bounded above by $u(R)e^{-(r-R)/(2n)}$ by comparison on the half-line (a positive interior maximum of the difference is impossible). Consequently
$$
          \|u(\cdot;E_n)\|_2\le\exp(2n\log n+Cn).
$$

The two eigenvalue equations in the common form domain give the exact identity
$$
 \int_0^1 h\,u_\mu u_\nu\,dr
        =(\Delta E_n)\langle u_\mu,u_\nu\rangle
$$
with the actual ground solutions. Use $w_{\mu,n}^0$ for the regular factor at the point energy $-1/n^2$, similarly for $\nu$. Pages 4–5 and 8 now give, uniformly for large $n\le M$,
$$
 \left|\int_0^1 r^{2n}h\,w_{\mu,n}^0 w_{\nu,n}^0\,dr\right|
 \le 2M\varepsilon\, e^{4n\log n+Cn}+ C B_n .
$$
Indeed $|h|\le4/r$, so the replacement estimate uses only the core. In particular no growing exterior solution at the substituted energy was integrated.

\newpage

# One transform for all orders

Write $*$ for multiplicative convolution on $(0,1]$, and $\|P\|_a=\int y^a\,d|P|(y)$ for $a>0$. We use signed measures with finite weighted norm. A point mass is denoted by $\delta_y$, with subscript now a radius. The measure
$$
        dJ(y)=4\log(1/y)\,\frac{dy}{y}
$$
has $\|J\|_a=4/a^2$; its $2n$ moment is exactly $1/n^2$.

For either $V$ define a family $P_r$ on $0\le r\le1$ by
$$
 P_r=\delta_1+\int_0^r dt\int_0^1 du\
    \delta_u * \big[t V(tu)\delta_1+t J\big]* P_{tu}.
$$
These are kernel integrals, equivalently defined by iterating, integrating product measures and pushing forward under multiplication. Absolute convergence in each weighted norm follows since
$$
 \int_0^1u^a(2/u+4/a^2)\,du=C_a
               =2/a+4/[a^2(a+1)] .
$$
The term of order $k$ is bounded by $(C_a r)^k/k!$. Thus $\|P_r\|_a\le e^{C_a r}$ and $\|P_r-\delta_1\|_a\le e^{C_a r}-1$.

Taking $2n$ moments and setting $s=tu$ gives exactly the integral equation of page 8 at the auxiliary energy. In particular the $n$ dependence of this energy is accounted for, despite having one family $P_r$.

\newpage

# Weighted potential to moments

Let $P_r^\mu,P_r^\nu$ refer to the respective potentials and set $A_r=P_r^\mu * P_r^\nu$. Define $T$ by
$$
 \int f(z)\,dT(z)=
 \int_0^1 r^2 H(r)\,dr\int y^3 f(ry)\,dA_r(y).
$$
This is a finite signed measure of uniformly bounded total variation. Since $r^2H=r^3h$, for $n\ge2$
$$
       \int z^{2n-3}\,dT(z)
          =\int_0^1 r^{2n}h\, w_{\mu,n}^0 w_{\nu,n}^0\,dr .
$$
The odd powers are intentional. The weight three leaves one positive power after two differentiations by parts.

## Inversion outside any central interval

Write $F=r^2H$. The leading term of $T$ is $F\,dr$ from $\delta_1$ in $A_r$. For every $0<b<1$ we claim
$$
                \int_b^1 |F(r)|\,dr\le C|T|([b,1])
$$
with **no** deterioration as $b$ decreases. Since $ry\le r$, sources below $b$ cannot enter the right-hand measurement. It suffices to make the remainder from $A_r-\delta_1$ a strict contraction in a fixed equivalent variation norm. This step concerns the signed transform, not a positivity assumption on the difference of potentials.

\newpage

# A uniform inverse estimate

Put $R_r=A_r-\delta_1$. By expanding the two series on page 10,
$$
                  \|R_r\|_a\le e^{2C_a r}-1 .
$$
In particular the bound tends to zero uniformly in $r$ as $a\to\infty$. We can choose a fixed $\lambda>0$ so that
$$
        \sup_{0<r\le1}\int y^3 e^{-\lambda r(1-y)}
                                          \,d|R_r|(y)<1/2 .
$$

Indeed choose $r_0>0$ so small that the $a=3$ bound is below $1/4$ for $r\le r_0$. For larger radii, first take $a>3$ so large that $e^{2C_a}-1<1/16$. Take $\eta>0$ small enough that $(1-\eta)^{3-a}\le2$. The portion with $y\ge1-\eta$ is then at most $1/8$. On the rest we have the factor $e^{-\lambda r_0\eta}$ times at most $e^{2C_3}-1$, giving the claim.

Consequently the weighted total variation of the remainder above $b$, with weight $e^{\lambda z}$, is at most
$$
               \tfrac12\int_b^1 e^{\lambda r}|F(r)|\,dr .
$$
By the triangle inequality this proves page 11 with constant $2e^\lambda$. It does not assume that $T$ has a smooth density. We next establish exactly the regularity needed for the filter.

\newpage

# Two derivatives of the kernel

Use the weighted norm at $a=1$. The integral on page 10 first gives a Lipschitz bound for $P_r$. For $r>0$ its derivative is
$$
    P'_r=\int_0^1 \delta_u*
         \big[rV(ru)\delta_1+rJ\big]*P_{ru}\,du .
$$
The integrand with its weight is bounded in norm by a constant. It depends continuously on $r>0$ after integration: $V$ is continuous there and the change in $P_{ru}$ is bounded by the Lipschitz estimate. Here and below bounds for integrals of measure kernels follow directly from the variation inequality; translations of a point mass need not be norm continuous in $u$.

We also have $|V'(s)|\le2/s^2$ almost everywhere on $s>0$, with local absolute continuity. Differentiating again gives
$$
                 \|P'_r\|_1\le C,\qquad \|P''_r\|_1\le C/r .
$$
In fact $|\partial_r(rV(ru))|\le4/(ru)$, canceled in $u$ by the weight, and differentiation of $P_{ru}$ gives $uP'_{ru}$. The formula is valid by integrating the derivatives over any compact $r$ interval in $(0,1)$ and applying Fubini; jumps of the enclosed charge cause no missing mass in the first derivative of $V$.

Convolution is bounded in these norms. Thus $A_r$, $A'_r$, and $r A''_r$ have uniformly bounded norms at weight one.

\newpage

# Regularity after radial rescaling

On the line, extend $F=r^2H$ by zero outside $[0,1]$. It is continuous. Inside, $|F|\le4r^2$, $|F'|\le Cr$ since $r|H'|\le4$, and
$$
        F''=2H+4rH'+r^2H''
$$
has bounded total variation as a measure, with the outer endpoint jump included. At zero $F,F'$ tend to zero.

For a smooth test $f$ of compact support, evaluate $\int f''\,dT$ via page 11. Use $y^3 f''(ry)=y\partial_r^2 f(ry)$ and integrate twice by parts against $F(r) A_r(dy)$. The differentiated kernel is
$$
        A_r\,dF'(r)+2 F'(r)A'_r\,dr+F(r) A''_r\,dr
$$
with $A_1$ used at the outer jump. All three terms have bounded total variation after the factor $y$, by page 13. This calculation may first be made above a positive lower endpoint and then passed to zero: both lower boundary terms vanish by the preceding estimates. Hence $T''$ is a finite measure of uniformly bounded variation.

It follows that $T=g\,dz$ with $g$ Lipschitz on the line, supported in $[0,1]$, and $\|g'\|_\infty+\|g''\|_{\rm TV}\le C$. Indeed integrate $T''$ twice from the left, using the zero extension to fix the affine ambiguity. In particular $g(0)=g(1)=0$. No extra smoothness of the source laws has been used.

\newpage

# A block of small moments

Let $K=\lfloor N/16\rfloor$ and $m=\lceil A K^{1/3}\rceil$, with $A$ a sufficiently large fixed constant. We claim that for every odd polynomial $p$ of degree at most $K$, bounded by one on $[-1,1]$ and vanishing to order at least $2m+1$ at zero,
$$
                \left|\int_0^1 p(z)g(z)\,dz\right|
                       \le C e^{-c m}.
$$
Here and below we take $L$ sufficiently large. For $1\le j\le K$ the coefficient of $z^j$ in $p$ satisfies
$$
                |p_j|\le 2(K+1)(C K/j)^j .
$$
To see this expand in Chebyshev polynomials $\cos(k\arccos z)$; their expansion coefficients for $p$ are at most two by cosine orthogonality. On $|z|=\rho\le1/2$, each basis polynomial of degree $k\le K$ has modulus at most $\exp(2K\rho)$ by integrating the derivative of $\arcsin z$ from zero. Apply Cauchy's bound at $\rho=j/(2K)$.

It would be much more costly to use just a uniform exponential bound for the coefficients at *all* orders. The low end of the usable block depends on this order-dependent estimate.

\newpage

# Balancing the two errors

Write $j=2n-3$ for each nonzero coefficient. Then $m+2\le n\le(K+3)/2$. By pages 9 and 11 each moment has an error term due to data and a term due to moving the two energies to a common value.

For the first terms the sum, even allowing $e^{O(K)}$ for all coefficient growth, is at most
$$
         2 M\varepsilon\exp\!\big(2(K+3)\log(K+3)+O(K)\big)
                     \le e^{-L/2}.
$$
Indeed $K\log K\sim L/16$.

For the other terms use $\log B_n=-4n\log n+O(n)$. Since $j=2n-3\ge n$ in this block, each contribution is bounded by
$$
   C(K+1)(C K/n)^{2n}\exp(-4n\log n+Cn)
              \le C(K+1)\left(\frac{C_0 K}{n^3}\right)^{2n}
$$
for a fixed $C_0$. Taking $A^3>2C_0$ makes the sum exponentially small in $m$, as claimed.

The bound is uniform over the polynomial family, including polynomials chosen after the two profiles are specified. The discarded orders $n\lesssim K^{1/3}$ have not been shown to be uninformative. This is a limitation of the energy substitution estimate, and will matter for the question on page 2.

\newpage

# Suppressing the missing powers

Choose $d$ the largest odd integer at most $K/(8m)$, and set
$$
 U(z)=\left(\frac{\sin(d\arcsin z)}{dz}\right)^2,\qquad
 P(z)=\sum_{j=m}^{2m-1}{2m-1\choose j}
                (1-U)^j U^{2m-1-j}.
$$
The removable value is $U(0)=1$. Oddness of $d$ makes $U$ an even polynomial of degree $2(d-1)$, by the angle addition formula. It lies in $[0,1]$ for $|z|\le1$ by $|\sin(dt)|\le d|\sin t|$.

Thus $0\le P\le1$ as a binomial tail, $\deg P\le K/2$, and $P$ vanishes to order at least $2m$. For $|z|\ge4/d$ within the unit interval, $U\le1/16$; summing the other half of the binomial expansion gives
$$
               1-P(z)\le 2^{2m-1}16^{-m}\le 4^{-m}.
$$

In particular, for each odd $k\le K/2$, the test $P(z)\cos(k\arccos z)$ satisfies page 15. This step isolates the loss of the innermost radial interval without amplifying the coefficient estimates by a large normalization.

\newpage

# Localizing the filtered moments

Extend $g$ oddly to $[-1,1]$ and put
$$
     G(\theta)=g_{\rm odd}(\cos\theta)|\sin\theta|,\qquad
     G_P(\theta)=G(\theta) P(\cos\theta).
$$
Both are even and $2\pi$ periodic, and both change sign under translation by $\pi$. Hence only odd cosine modes occur. By changing variables on $[0,\pi]$, every Fourier coefficient of $G_P$ through frequency $K/2$ in absolute value is $O(e^{-cm})$ by pages 15 and 17.

Moreover $\|G''\|_{\rm TV}\le C$ per period. On each quadrant, $g'_{\rm odd}(\cos\theta)$ has bounded variation because cosine is monotone there; multiplication by smooth trigonometric factors preserves this bound. $G$ itself has no jumps by the endpoint values and continuity, so possible jumps of first derivatives cost only bounded point masses.

Use a nonnegative even kernel with ordinary integral one over $[-\pi,\pi]$:
$$
 J_K(t)=a_K\left(\frac{\sin(qt/2)}{\sin(t/2)}\right)^{10},
                   \qquad q=\lfloor K/10\rfloor .
$$
It is a trigonometric polynomial of degree $5(q-1)\le K/2$ by the geometric sum formula. Consequently $\|J_K*G_P\|_\infty\le C K e^{-cm}$, now using ordinary periodic convolution.

\newpage

# Recovery off the center

For $|t|\le\pi$,
$$
             J_K(t)\le C K(1+K|t|)^{-10}.
$$
Indeed the ratio in the formula is at most $\min(q,\pi/|t|)$ in modulus, and at least $c q$ on $|t|\le1/q$. The latter bounds the normalizer by $Cq^{-9}$.

The $L^1$ norm of the centered second difference of $G$ at step $t$ is at most $t^2\|G''\|_{\rm TV}$, by integration against the triangular kernel. Evenness and the second moment of $J_K$ then give
$$
                     \|G-J_K*G\|_1\le C K^{-2}.
$$

Set $b=8/d\asymp m/K$. Where $|\cos\theta|\ge b$, shifts $|t|\le4/d$ leave $|\cos(\theta-t)|\ge4/d$. Thus on this region
$$
 |J_K*(G-G_P)|\le C\big(4^{-m}+(K/d)^{-9}\big)\le C K^{-2},
$$
using boundedness of $G$ and the kernel tail. In particular we have not differentiated the filter.

Combining with page 18, changing back to the radial variable and applying pages 11–12 gives
$$
         \int_b^1 r^2|H(r)|\,dr\le C\int_b^1 |g(z)|\,dz
                    \le C K^{-2}.
$$

\newpage

# Back to radial charge

Extend $H$ by zero beyond the unit radius as on page 7. Use the forward difference with step $b$. For almost every $r\ge b$,
$$
 |H'(r)|\le b^{-1}\big(|H(r+b)|+|H(r)|\big)
                           +|H''|([r,r+b]).
$$
Indeed the difference quotient is the average derivative and the derivative has bounded variation away from zero.

Multiply by $r$ and integrate from $b$ to one. In the difference terms $r/b\le r^2/b^2$ and the shifted weight is no larger than the weight at the shifted point. In the measure term, a given $s$ occurs over length at most $b$ with $r\le s$. Hence
$$
  \int_b^1 r|H'|\,dr\le 2 b^{-2}\int_b^1 r^2 |H|\,dr
                      + b\int_{[b,1]} s\,d|H''|(s)
                   \le C(K^{-2}/b^2+b).
$$
The integral of $|H|$ there is also bounded by $C K^{-2}/b^2$. In the center use $|\sigma([0,r])|\le1$ directly. Since $2\sigma([0,r])=rH'-H$ almost everywhere, we conclude that
$$
          W\le C(b+K^{-2}/b^2)\le C N^{-2/3}.
$$
This proves the upper bound and exact injectivity. For the latter, apply the estimate at arbitrarily small errors and use that right-continuous cumulative distributions with $W=0$ coincide.

\newpage

# A comparison with the moment model

There is a useful control problem with a matching rate. Define artificial levels
$$
        \widetilde E_n=-1/n^2+
                  \frac{\int s^{2n}\,d\mu(s)}{n(2n+1)I_n},
$$
and use the same line differences. This replaces the shift by the **upper bound** of page 4. Even point-state first-order perturbation would retain the exponential in the integral; this surrogate does not.

The argument of pages 5–6 applies to the artificial levels as well (off the mass constraint just use the formula). For an upper bound at error $\varepsilon$, telescope as on page 5. For $n\le K=\lfloor N/16\rfloor$,
$$
          \left|\int s^{2n} d\sigma(s)\right|
          \le 2 M\varepsilon\, n(2n+1)I_n\le e^{-L/2}
$$
for large $L$. The zeroth moment vanishes.

Test against any 1-Lipschitz $f$ on $[0,1]$ with $f(0)=0$. The even periodic function $f(|\cos\theta|)$ is 1-Lipschitz. Convolution with $J_K$ approximates it uniformly within $C/K$ by the first absolute moment estimate on page 19. The result is a polynomial in $\cos\theta$ of degree at most $K/2$ involving only even powers, by its symmetries.

\newpage

# Where the arguments separate

The polynomial is bounded by one on $[-1,1]$, so the sum of absolute coefficients is $e^{O(K)}$ by page 15. Its pairing with the charge difference is exponentially small. Hence
$$
                   \left|\int f\,d\sigma\right|\le C/K.
$$
Taking $f$ to have derivative equal to minus the sign of the cumulative difference realizes $W$ by integration by parts. Thus the surrogate modulus is exactly of order $1/N$.

## Why this does not resolve the physical model

A one-sided estimate for the individual shifts cannot be subtracted as if it gave the same estimate for profile differences. The signed differences may be much smaller than either shift. In the exact analysis the substituted energy makes one common transform possible, but incurs errors even if a finite prefix of the true levels matches exactly.

Also, rapid decay at high angular momenta does not mean that the tail contains no independent information. The upper bound only used powers above the growing cutoff on page 15. For example if two laws agree in all sufficiently high lines, one may apply the proof at arbitrarily small error, since the retained block eventually uses only those lines. In this case the individual energies in the tail also agree by their limit at zero.

The missing estimate is quantitative. A proof for a fixed smooth shape family, or one with an unspecified profile-dependent constant, need not control the supremum over $\mathcal P$.

\newpage

# An explicit ambiguity at finite precision

The file named **shells.json** gives one example. The two radial laws have masses on $i/5$ for $0\le i\le5$. Their numerators for the common denominator $2\,500\,000\,000\,000\,000$ are
$$
\begin{array}{r|rr}
 i&\mu&\nu\\\hline
0&173983206154813&6016793845187\\
1&33971518806950&366028481193050\\
2&391223425625500&108776574374500\\
3&315982337811900&484017662188100\\
4&729299339070775&670700660929225\\
5&855540172530062&864459827469938
\end{array}
$$
With $p_i$ the normalized entries in either column, $\sum p_i=1$ and $\sum i^2p_i=15$. The cumulative differences are constant between nodes, giving
$$
     W=\frac{15906623178193}{390625000000000}>0.04072 .
$$
The exact verifier gives $D<8.075\times10^{-10}$. In particular $\omega(10^{-9})>0.04072$. A single such example cannot disprove the asymptotic claim.

## How it was found

We varied weights in the null space of the mass and second-moment rows. We looked for opposite perturbations of a base profile sharing the first three energies by matching the regular core solution with an inward shot from large radius. After rounding the interior weights, the two endpoint weights were solved for exactly. Neither the search nor equality of the three floating-point energies is used as proof.

\newpage

# Checking the low levels

For each law and each $n=1,2,3$, use a compactly supported trial $u=r^n f$. The file records knots with $f,f',f''$ in one common arbitrary scale, joined by quintic Hermite interpolation. The final three values vanish, and the function is zero above the last knot. At zero the reduced wave function has the correct form boundary value. On a mesh interval, $V=-a-b/r$ with constant $a,b$, so applying the radial Hamiltonian gives
$$
 v=-r^{n-1}\big[r f''+2n f'+(ar+b)f\big].
$$
This is square integrable even at $n=1$. There are no derivative jumps, and the distributional action on the open half-line gives the operator action by form density.

Put
$$
 e=\frac{\int uv}{\int u^2},\quad
 s^2=\frac{\int v^2}{\int u^2}-e^2,\qquad \beta=-1/(n+1)^2 .
$$
All integrals are rational. Require $e<\beta$. By the second-level comparison on page 4 and Temple's inequality,
$$
                  e-\frac{s^2}{\beta-e}\le E_n\le e .
$$
Indeed $(x-E_n)(x-\beta)$ is nonnegative on the spectrum. Its expectation gives $s^2+(e-E_n)(e-\beta)\ge0$, and the upper bound is variational. Neither an unverified node count for the trial nor the accuracy of the outer shooting condition is needed.

\newpage

# Reproduction and independent audit

For each level of the common prefix the two enclosures give an upper bound on the absolute energy difference by taking the larger cross-endpoint difference. For levels beyond that prefix take $B_n$ from page 5. Bound each line by the sum of its two level bounds. By monotonicity only the first fully uncomputed line needs checking in addition to lines touching the prefix.

In the example all six individual widths are below $4.1\times10^{-15}$. The tail starts with
$$
             B_4<8.074\times10^{-10},\qquad
             B_5<1.261\times10^{-13}.
$$
The largest bound from this procedure is $B_4+B_5$. This estimates the possible difference, not its actual size.

## Second implementation

The main checker uses polynomials in the distance from the left endpoint and integrates their products by antiderivatives. The audit assembles Bernstein coefficients from both ends, forms $u$ first and applies the kinetic and centrifugal terms separately. It uses that the integral of a Bernstein polynomial on the unit interval is the mean of its coefficients. Each endpoint of every rational energy interval must agree exactly across the implementations.

The audit also tries a negative mass, an incorrect second moment, omission of a shell knot, a corrupted trial, a tighter line tolerance and an excessive distance claim. Each must fail verification. Failure at a tighter tolerance does not prove the true spectra violate that tolerance.

See the guide for commands. This is a checker for finite lower witnesses, not for universal upper bounds or asymptotic claims.

\newpage

# Sources and scope

## Atomic and nuclear physics

* Saito et al., [Muonic X-Ray Measurement for the Nuclear Charge Distribution: the Case of Stable Palladium Isotopes](https://arxiv.org/abs/2204.03233v2). Experimental lines, fitted Fermi parameters and Barrett moments.
* Xie, Li and Liang, [higher radial moments from muonic atom spectroscopy](https://doi.org/10.1103/PhysRevC.109.034309), [preprint](https://arxiv.org/abs/2310.09546v1). A theoretical benchmark for lead, not worst-case stability.
* Jentschura, Mohr and Tan, [Rydberg states of one-electron ions](https://arxiv.org/abs/1003.3706v1). Suppression of nuclear-size effects for circular states.

## Neighboring inverse problems

* Ramm, [partial fixed-energy phase shifts](https://arxiv.org/abs/math-ph/9911033v1); Daudé and Nicoleau, [local inverse scattering](https://arxiv.org/abs/1502.02276v2), Theorem 1.4. These concern scattering data at fixed energy.
* Macià, Meroño and Sánchez-Mendoza, [Born approximation in the fixed energy Calderón problem](https://arxiv.org/abs/2501.05889v2). Radial boundary data, with a different spectral parameter regime.
* Musco, Musco, Rosenblatt and Singh, [Sharper Bounds for Chebyshev Moment Matching](https://arxiv.org/abs/2408.12385v3). The input moments in that setting are supplied directly.

We did not locate a prior statement or resolution of page 2. The question and estimates here are proposed for review, not attributed to these references. An answer needs to handle all admissible profiles and the exact, varying bound-state energies.
