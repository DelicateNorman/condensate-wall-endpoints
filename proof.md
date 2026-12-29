# 1. Two ends of a condensate interface

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal proposers, including equal supervision and computing resources.

A strongly separated binary condensate has a narrow region in which the two species overlap. In a hard box the slope of the limiting profile vanishes where the interface reaches a wall. Does the first energy term specific to these endpoints have a universal coefficient?

## Model

Work at equal healing lengths and coexistence, with fixed chemical potentials, real amplitudes and no circulation. Lengths are in healing lengths. The full box is $(-L,L)\times(0,H)$ with Dirichlet walls and species exchanged under $x\mapsto-x$. Use the right half
$$
 D=(0,L)\times(0,H),\qquad (\pi/L)^2+(\pi/H)^2<1 .
$$
For $K>1$ take the minimum **per half box**
$$
 E_K=\min\int_D\left[
 \tfrac12(|\nabla u|^2+|\nabla v|^2)
 -\tfrac12(u^2+v^2)+\tfrac14(u^4+v^4)+\tfrac K2 u^2v^2\right].
 \tag{1}
$$
Use $H^1(D)$ pairs vanishing on the three exterior sides with equal traces $u=v$ on $x=0$. We may take $u\ge v\ge0$: absolute values and pointwise sorting preserve the energy and boundary conditions. No symmetry in $y$ is required. Conversely reflection reconstructs the exchanged pair in the full box. We have omitted a constant bulk energy. Existence follows by the direct method, with compact embedding into each finite $L^p$.

Let $S>0$ solve $-\Delta S=S-S^3$ on $D$, zero on **all** sides. Set $E_\infty$ equal to (1) evaluated at $(S,0)$, and
$$
 a(y)=S_x(0,y),\qquad c_0=a'(0),\quad c_H=-a'(H).
$$
Both $c$'s are strictly positive. They are equal for a rectangle; we display both because they correspond to separate ends.

\newpage

# 2. Proposed endpoint law

Use the positive entire one-dimensional profile
$$
 U''=UV^2,\quad V''=VU^2,\quad V(t)=U(-t),\quad
 U'(+\infty)=1,\quad V(+\infty)=0 .
$$
Write $\ell=\lim_{t\to\infty}(U(t)-t)$. Define
$$
 A=\frac{2\ell}{3}\int_0^H a(y)^{3/2}\,dy,\qquad
 B=\min_g Q(g),\qquad
 Q(g)=\tfrac12\int_D [|\nabla g|^2+(3S^2-1)g^2],
$$
where $g\in H^1(D)$ has trace $\ell\sqrt a$ at $x=0$ and zero on the three exterior sides. Set $\delta=K^{-1/4}$.

**Question.** Does a single $\Xi\in(0,\infty)$ work for all the fixed rectangles of page 1 in
$$
 \lim_{K\to\infty}
 \frac{E_K-E_\infty+\delta A-\delta^2 B}
      {\delta^{8/3}(c_0^{2/3}+c_H^{2/3})}=\Xi \ ?
 \tag{2}
$$
No uniformity as a side length or the spectral gap varies is requested.

## What we prove for review

For each such box,
$$
 E_K=E_\infty-\delta A+\delta^2 B+o(\delta^2),\qquad
 E_K\le E_\infty-\delta A+\delta^2 B+O(\delta^{8/3}).
 \tag{3}
$$
The second estimate is **one-sided**. The lower argument does not control the sign or even boundedness from below at the scale in (2). The proof is variational, with no hypothesis of an expansion of the minimizing fields. We also enclose $\ell$ and give numerical tests of (2).

Near a wall $S\sim cxy$, using $y$ measured from that wall. Equating the local layer width $\delta/\sqrt{cy}$ to $y$ gives length $\delta^{2/3}c^{-1/3}$. The amplitude there has scale $\delta^{4/3}c^{1/3}$; its square is the gradient energy scale in two dimensions. This motivates but does not prove (2).

\newpage

# 3. Outer fields and the trace at a wall

The scalar energy has a nonzero nonnegative Dirichlet minimizer: test a small first eigenfunction, using the strict inequality on page 1. It is positive by the maximum principle. The usual uniqueness for this logistic equation also follows from the ground-state identity. For any positive solution $S$, the quadratic form with potential $S^2-1$ is nonnegative on $H_0^1(D)$ by testing first with compactly supported $\varphi$:
$$
 \int_D [|\nabla\varphi|^2+(S^2-1)\varphi^2]
 =\int_D S^2|\nabla(\varphi/S)|^2 .
$$
Consequently the scalar energy at any $w\in H_0^1$ exceeds or equals that at $S$ plus $\frac14\int(w^2-S^2)^2$, by completing the square. Also $Q$ is coercive on $H_0^1$: add $2S^2$ to the potential and use compactness in $L^2$ to obtain a strict gap.

Odd reflections across the sides give a smooth real analytic solution near each corner by elliptic regularity for the polynomial equation. The first nonzero Taylor part there is harmonic and odd in both variables. Positivity in the quadrant forces degree two, with positive multiple of the product of inward distances. By the Hopf lemma and compactness,
$$
 a\asymp d,\qquad |a'|\le C,\qquad
 |S(x,y)-a(y)x|\le C d x^3,\qquad d=\min(y,H-y,1).
 \tag{4}
$$
The last bound uses oddness in $x$ and vanishing of $S$ and its tangential derivatives at the two horizontal walls. The differentiated estimate for $S_x-a$ is $O(d x^2)$.

## The minimizing outer correction $Z$

Near either end use polar coordinates $x=r\cos\theta$, $y=r\sin\theta$ in inward coordinates. The trace $\ell\sqrt a$ has leading extension
$$
 Z_0=\ell\sqrt{2c}\,r^{1/2}\sin(\theta/2).
$$
It is harmonic and in $H^1$. Subtracting a cutoff copy at each end leaves boundary values $O(y^{5/2})$, smooth away from the corners, admitting a $C^2$ extension by multiplying the boundary remainder by a smooth cutoff in $x$.

\newpage

# 4. The half-line energy

It follows from page 3 that $B$ has a unique minimizer $Z$ solving $(-\Delta+3S^2-1)Z=0$. Near either endpoint,
$$
 |Z|\le C\sqrt r,\qquad |\nabla Z|\le C/\sqrt r. \tag{5}
$$
Indeed after subtraction of the extensions on page 3 the zero-trace remainder has Laplacian in every finite $L^p$ (use $H^1\subset L^p$). Odd reflection of the Poisson equation across the straight sides and local regularity give bounded first derivatives of that remainder. Away from the endpoints $Z$ and its first derivatives are bounded.

## A free end at $T$

For locally $H^1$ profiles $P\ge R\ge0$, $P(0)=R(0)$, put
$$
 J_T(P,R)=\tfrac12\int_0^T[(P'-1)^2+(R')^2+P^2R^2]\,dt-P(0).
$$
Write $m_T$ for the infimum, and $m=m_\infty$ using finite integral on the half-line. For $T\ge1$ and $J_T$ bounded above, the integral and $P(0)$ are bounded uniformly. Indeed
$$
 P(0)=R(0)\le\|R\|_{L^4(0,1)}+\|R'\|_{L^2(0,1)}
$$
and $R^4\le P^2R^2$. Use Young's inequality to absorb both terms. In particular $m_T$ is bounded below, and $m_T\le0$ by $(t,0)$. For $T<1$ the same estimate on $(0,T)$ with multipliers $T^{-1/4}$ and $\sqrt T$ gives $m_T\ge-C T^{-1/3}$.

Compactness on bounded intervals gives minimizers including at infinity. The infima increase to $m$ as $T\to\infty$ by restriction and local compactness. On any finite interval, rewriting the derivative and trace terms gives
$$
 J_T=\tfrac12\int_0^T[(P')^2+(R')^2+P^2R^2]\,dt+T/2-P(T).
$$
Taking absolute values and sorting cannot increase this expression. Thus ordinary variations preserving equal initial traces are allowed at a minimizer, also for compactly supported variations on the half-line.

\newpage

# 5. Identifying the layer constant

The equations are $P''=PR^2$, $R''=RP^2$, with $P'(0)+R'(0)=0$. At a finite free end $P'(T)=1$, $R'(T)=0$. At infinity $P(t)=t+O(1+\sqrt t)$ by the energy bound, and $R\in L^4$ is nonnegative convex, hence decreases to zero. In both cases $R$ is decreasing and $P$ increasing. Both components are positive: zero initial values would force both initial derivatives zero by nonnegativity and the sum condition, and a later zero would contradict the ODE and the end conditions.

On the half-line $R$ and its derivative decay at least as fast as $C\exp(-c t^2)$ for some $c>0$. For large $t$, $P\ge t/2$; compare $R$ on $[t/2,\infty)$ with an exponential of rate $t/4$ and integrate the equation for the derivative. Convexity and $P'-1\in L^2$ give $P'\to1$. Integrating $P''$ now gives
$$
 P=t+\ell+O(\exp(-c t^2)),\qquad P'=1+O(\exp(-c t^2)).
$$
Reflect and exchange the components at zero. The entire solution is the profile on page 2 by the uniqueness theorem of Berestycki, Terracini, Wang and Wei, with scale and translation fixed by slope and symmetry. Write $U,V$ for it.

## Two identities

Let $W=\frac12\int_0^\infty U^2V^2$. The conserved quantity $(U')^2+(V')^2-U^2V^2$ is one by the far field. Therefore
$$
 m=\int_0^\infty (1-U'+U^2V^2)\,dt-U(0)=-\ell+2W .
$$
Test $\lambda^{-1}(U,V)(\lambda t)$, $\lambda>0$. Its energy is $(m-W)/\lambda+W/\lambda^5$, stationary at one. Thus $m=-4W=-2\ell/3<0$. For target slope $a>0$, replace $1$ by $a$ in the derivative square and $-P(0)$ by $-aP(0)$. Rescaling both amplitude and argument by $\sqrt a$ gives the factor $a^{3/2}$ in (3).

\newpage

# 6. A quantitative truncation lemma

There are constants $C,c>0$ such that
$$
 0\le m-m_T\le g(T),\qquad
 g(T)=
 \begin{cases}
 C T^{-1/3},&0<T<1,\\
 C\exp(-cT^2),&T\ge1.
 \end{cases} \tag{6}
$$
Only large $T$ needs proof. For a finite minimizer the bound on page 4 implies $P(t)\ge t/2$ on $[T/2,T]$, and $P(T)=O(T)$. By comparison on this interval with a multiple of $\cosh((T-t)T/4)$, matching the value at $T/2$ and the zero derivative at $T$, we get $R(T)\le C\exp(-cT^2)$. Extend $P$ with slope one and continue $R$ by $R(T)\exp(-T(t-T))$. The cost is bounded by $CT R(T)^2$, proving (6) with adjusted constants.

## Endpoint control for almost optimal slices

For any competitor define $b_T=J_T-m+g(T)\ge0$. For $1\le M\le T$,
$$
 |P(T)-T-(P(M)-M)|
 \le C\sqrt{T b_T}+C\exp(-c' M^2). \tag{7}
$$
Indeed on any part of $[r,T]$, $r\ge1$, the integral of $(P'-1)^2$ is at most $2(b_T+g(r))$ by restriction. Apply Cauchy–Schwarz on the consecutive pieces starting at $M,2M,4M,\ldots$ and sum.

Consequently if $T\to\infty$ and $T b_T\to0$, then $P(T)-T\to\ell$. Any subsequence has a further subsequence converging uniformly on compact sets to a half-line minimizer by page 4, lower semicontinuity and $J_T\to m$. Apply (7) first at fixed $M$ and then let $M\to\infty$. No quantitative uniqueness estimate or assumed rate of convergence of the minimizing profiles is needed.

\newpage

# 7. Compactness and a first energy estimate

From (1), minimizers can be taken with $0\le v\le u\le1$ by sorting and clipping. As $K\to\infty$, $(u,v)\to(S,0)$ in $H^1(D)$ and $K\int u^2v^2\to0$. Indeed comparison with $(S,0)$ gives bounded gradients and $uv\to0$ in $L^2$. Any subsequential limit has $v=0$ by ordering and then zero trace of $u$ on the fourth side. Scalar minimality forces equality in the lower bound and $u=S$ in the limit. Compactness of the lower-order terms now gives strong convergence.

Write $h=u-S$. Expanding exactly, with the outward normal derivative $-a$ at $x=0$,
$$
\begin{aligned}
 E_K-E_\infty={}&-\int_0^H a\,u(0,y)\,dy+Q(h)+\int_D(Sh^3+h^4/4)\\
 &+\tfrac12\int_D[|\nabla v|^2-v^2+v^4/2+\delta^{-4}u^2v^2].
\end{aligned} \tag{8}
$$
Use the same expansion for a trial pair with its own energy. We claim
$$
 M^2:=\|h\|_{H^1}^2+\|v\|_{H^1}^2+\delta^{-4}\int_D u^2v^2=O(\delta).
$$
The common trace obeys
$$
 \int_0^H v(0,y)^3dy
 \le3\int_D v^2|v_x|\le C\delta^2 M^2 .
$$
If $M^2/\delta\to\infty$ along a subsequence, the boundary term in (8) divided by $M^2$ vanishes, being bounded by $C(\delta/M^2)^{2/3}$. Also $\int_D v^4\le\delta^4 M^2$, so $v/M\to0$ in $L^2$. By compactness a weak $H^1$ limit of $h/M$ has zero boundary trace (the same trace as $v/M$). Both cubic and quartic terms after division tend to zero by the strong convergence and Sobolev embedding.

\newpage

# 8. Removing a thin strip

As $E_K\le E_\infty$, the normalized limit in (8) gives $Q$ of the weak limit at most zero. Coercivity on $H_0^1$ forces the limit to vanish. Strong $L^2$ convergence to zero in the normalized variables now forces all the gradient and interaction terms divided by $M^2$ to vanish by (8), contradicting its definition. This proves the claim. In particular
$$
 \int_0^H u(0,y)^2dy=O(\delta^2),\qquad
 \int_D v^2=O(\delta^{5/2}).
$$

Use strip width $\rho=\delta^{5/8}$ and outer domain $D_\rho=D\cap\{x>\rho\}$. Denote integration over the removed strip by $\int_{\rm in}$. Then
$$
 \int_{\rm in} h^2=O(\rho\delta^2+\rho^2\delta)=o(\delta^2)
$$
by the trace bound and integration in $x$. By (4), replacing $h_x$ by $u_x-a$ in the integrated square there costs
$$
 O(\rho^{5/2}\sqrt\delta+\rho^5)=o(\delta^2).
$$
These estimates use no control of the slopes away from zero at the wall.

## The slice inequality

At a fixed $y$ with $a=a(y)>0$ put
$$
 t=x\sqrt a/\delta,\quad T=\rho\sqrt a/\delta,\quad
 (P,R)=(u,v)/(\delta\sqrt a).
$$
The strip integral in $x$ of half the sum of $(u_x-a)^2,v_x^2,\delta^{-4}u^2v^2$, less $a\,u(0,y)$, is exactly $\delta a^{3/2}J_T$. Introduce
$$
 X=\int_0^H \delta a^{3/2} b_T\,dy\ge0.
$$
By (4) and (6), $\int_0^H\delta a^{3/2}g(T)\,dy=O(\delta(\delta/\rho)^5)=o(\delta^2)$. Near each end substitute $d=(\delta/\rho)^2 z$ and use the integrability of $z^{3/2}g(C\sqrt z)$; away from the ends decay is exponential.

\newpage

# 9. Matching the outer trace

Keeping the strip cost above and dropping other nonnegative terms in (8) gives
$$
 E_K-E_\infty+\delta A\ \ge\
 X+ Q_{D_\rho}(h)+\int_{D_\rho}(Sh^3+h^4/4)-o(\delta^2). \tag{9}
$$
Here $Q_{D_\rho}$ restricts the integral defining $Q$. We use the upper bound $E_K-E_\infty+\delta A\le O(\delta^2)$, proved independently on pages 10–12.

Put $N^2=X+\|h\|_{H^1(D_\rho)}^2$. We claim $N^2=O(\delta^2)$. Suppose instead that $N/\delta\to\infty$. Transfer the outer rectangle affinely onto $D$ by stretching only the $x$ coordinate, with factors tending to one. The transported $h/N$ has a subsequential weak $H^1$ limit with strong $L^2$ convergence, **including** strong $L^2$ trace convergence. Its trace on the three exterior sides vanishes.

To check the fourth side, pass to a further subsequence such that $\delta a^{3/2}b_T/N^2$ times $\rho$ tends to zero almost everywhere in $y$ (its integral is at most $\rho$). At fixed such $y$ we have $T\to\infty$. The page 4 coercive estimate with $J_T\le m+b_T$ gives $|P(1)|\le C(1+\sqrt{b_T})$. Hence (7) yields
$$
 |h(\rho,y)|\le C\delta\sqrt a(1+\sqrt{T b_T})+O(\rho^3).
$$
The square of $\delta\sqrt{aT b_T}$ is $\rho\delta a^{3/2} b_T$. Thus the normalized trace vanishes almost everywhere in the limit. As on page 7, (9) forces the weak limit to vanish and contradicts the normalization. Here $N\to0$ follows first from (9) and page 7, so the higher powers divided by $N^2$ vanish.

\newpage

# 10. Lower conclusion and trial pair

Now use $h/\delta$ on the stretched outer domains. Along a subsequence realizing the lower limit, extract again so that $\rho\delta a^{3/2}b_T/\delta^2\to0$ almost everywhere. For each such $y$ this says $T b_T\to0$ since $a(y)>0$. Formula (7) and the conclusion of page 6 give
$$
 h(\rho,y)/\delta=\sqrt a\,(P(T)-T)+O(\rho^3/\delta)
       \longrightarrow \ell\sqrt a .
$$
Hence the weak limit is admissible for $B$. By compactness of the lower-order terms and lower semicontinuity in (9),
$$
 \liminf_{\delta\downarrow0}(E_K-E_\infty+\delta A)/\delta^2\ge B .
$$

## Recovery construction

For the sharper upper bound use $r_0=\delta^{2/3}$, independent of the previous strip. Let $\chi$ be a smooth cutoff, zero up to 1 and one from 2 onward, with $0\le\chi\le1$. Cut off $Z$ radially at the two ends by $\chi(r/r_0)$ to give $Z_c$. By (5),
$$
 Q(Z_c)=B+O(r_0),\qquad Z_c(0,y)=\chi(d/r_0)\ell\sqrt a .
$$
Take $\eta$ smooth, one up to $1/4$ and zero from $1/2$ onward. Set
$$
 w=\delta/\sqrt a,\quad t=x/w,\quad
 \lambda=\chi(d/r_0)\eta(x/d),
$$
$$
 P_c=\delta\sqrt a\,\lambda(U(t)-t-\ell),\qquad
 R_c=\delta\sqrt a\,\lambda V(t).
$$
Our pair is
$$
 u=S+\delta Z_c+P_c,\qquad v=R_c .
$$
It has equal traces at zero and the required exterior zeros. It belongs to $H^1$ (the cutoffs remove the ends, and $d$ is Lipschitz). Sign and ordering can be restored without cost. In (8) first set aside $\delta^2 Q(Z_c)$. The trace term stays in the layer calculation. All higher powers of $h$ alone have integral $O(\delta^3)$ by boundedness of $Z$ and the decaying profiles.

\newpage

# 11. Recovery near and away from the ends

With $d\le2r_0$, any correction $P_c,R_c$ is confined to $r_0\le d\le2r_0$, $x\le d/2$. There $w\asymp r_0$. The two corrections, $S$ and $\delta Z_c$ are $O(r_0^2)$, with gradients $O(r_0)$. The area is $O(r_0^2)$. The trace term on $d\le2r_0$, local gradient terms and interaction thus cost $O(r_0^4)=O(\delta^{8/3})$ in absolute value. The corresponding portion of $\delta A$ is also $O(\delta r_0^{5/2})=O(\delta^{8/3})$.

## Away from the ends: tangential and lower-order terms

Suppose $d\ge2r_0$. On $x\le d/2$ we have
$$
 |Z|\le C\sqrt d,\qquad |\nabla Z|\le C/\sqrt d.
$$
For some $c>0$ (which can decrease in estimates), the bounds on page 5 and $|a'|\le C$ give
$$
 |P_c|+|R_c|\le C\delta\sqrt d\,e^{-ct^2},\qquad
 |(P_c)_y|+|(R_c)_y|\le C\delta d^{-1/2} e^{-ct^2}.
$$
Indeed differentiating $t$ costs a factor at most $Ct/d$, and the cutoff derivative is $O(1/d)$ almost everywhere. Integrating first in $x$ shows that the terms
$$
 \tfrac12[(P_c)_y^2+(R_c)_y^2]+\delta Z_y (P_c)_y
$$
are bounded in absolute integral at fixed $y$ by $C\delta^3 d^{-3/2}$. Integration over $d\ge2r_0$ costs $O(\delta^3/\sqrt{r_0})=O(\delta^{8/3})$. The remaining quadratic potential terms involving $P_c$ or $R_c$ cost at most $C\delta^2 d w$ per slice and hence $O(\delta^3)$ in all. The fourth power of $v$ is smaller still.

We must retain the normal gradient cross term $\delta Z_x(P_c)_x$: estimating it separately by absolute values would not suffice.

\newpage

# 12. Cancellation at second order

At fixed $d\ge2r_0$, use $t=x/w$, $J=d/w\gtrsim1$, and write
$$
 p=P_c/(\delta\sqrt a),\quad q=R_c/(\delta\sqrt a),
 \quad M=t+\ell+p,
$$
$$
 \theta=(Z(x,y)-Z(0,y))/\sqrt a,\qquad
 \sigma=(S(x,y)-ax)/(\delta\sqrt a).
$$
Thus $u=\delta\sqrt a(M+\theta+\sigma)$. In units of $\delta a^{3/2}$, the remaining slice cost in (8) is
$$
 -U(0)+\int_0^{L/w}\left[
 \tfrac12(p_t^2+q_t^2)+p_t\theta_t+
 \tfrac12(M+\theta+\sigma)^2 q^2\right]dt .
$$
The expression with $\theta=\sigma=0$ is $m+O(e^{-cJ^2})$: $p=U-t-\ell$ and $q=V$ up to $J/4$, and the cutoff only changes Gaussian tails.

The terms linear in $\theta$ give
$$
 \int (p_t\theta_t+M q^2\theta)\,dt
   =\int (M q^2-p_{tt})\theta\,dt=O(e^{-cJ^2}).
$$
Indeed $\theta(0)=0$, the correction vanishes near the other endpoint, and $U''=UV^2$ gives exact cancellation up to the cutoff. On its support $|\theta|\le Ct/J$ and $|\sigma|\le Cw^2 t^3$ by pages 3 and 11. The remaining error, from the linear term in $\sigma$ and the square of $\theta+\sigma$, is at most $C(w^2+J^{-2})$ using Gaussian moments and bounded $w$.

Restoring units, the total error over these slices is bounded by
$$
 C\int_{d\ge2r_0}\delta^3(d^{1/2}+d^{-3/2})\,dy=O(\delta^{8/3})
$$
since $e^{-cJ^2}\le C/J^2$. Together with pages 10–11 this proves the upper bound in (3), completing both claims.

\newpage

# 13. A checked value of the intercept

The independent illustration uses
$$
 0.6484406277000335174130<\ell<0.6484406277000335174134.
$$
Here is a verification of the numerical bound, which is not needed for the asymptotic proof. Start the same inner equations with
$$
 u=v=1,\quad u'=p,\quad v'=-p
$$
at zero. **layer.py** uses 220-bit balls and the two endpoints in **layer.json**. It finds $v'(5)>0$ at the lower one and $v(5)<0$ at the upper one.

## Why this brackets the solution

Until $v$ vanishes or turns, $0<v\le1$, $u$ increases and $u''\le u$. No finite-time blowup can preempt those events. Once $v$ vanishes it continues negative with decreasing derivative, and once it turns positive in derivative it increases thereafter. Both events are transverse and open in $p$. Hence between the two inputs there is a trajectory with neither event at any finite time. Along it $v$ decays at least exponentially ($u\ge1$), then at least as a Gaussian since $u\ge1+pt$. Also $u$ grows at most exponentially, so $u'$ has a finite limit $s=\sqrt{2p^2-1}$ by the conserved quantity. Reflection and uniqueness identify this shot after normalization.

For $x\ge5$ bound $v(x)$ by $v(5)\exp(-u(5)(x-5))$ and $u(x)$ by $u(5)+s(x-5)$. Integrating $(x-5)u''$ bounds the error of $u(5)-5s$ by $v(5)^2(1/(4u(5))+s/(4u(5)^3))$. Divide by $\sqrt s$ to obtain the unit-slope intercept.

## Rigorous Taylor recursion

Use $N=62$, step $h=1/32$, initial component magnitudes at most $D$, slopes at most $D^2$. Taylor coefficients of order $j$ are bounded by $D^{j+1}$: the cubic convolution at order $j$ has $(j+1)(j+2)/2$ terms before division by $(j+1)(j+2)$. With $t=hD<1$ the resulting convergent series solves the IVP. Tail bounds are $D t^{N+1}/(1-t)$ for values and $D^2 t^N(N+1-Nt)/(1-t)^2$ for slopes.

\newpage

# 14. What the finite boxes suggest

These calculations are exploratory, not error-bounded estimates of (2). Write $D_\delta$ for its quotient. We obtained the following at element degree nine, with the second coordinate reflected at midheight for the numerical branch. Dimensions refer to the half box.

\begin{center}
\begin{tabular}{rrrrrr}
$(L,H)$ & $B$ & $D_{.05}$ & $D_{.0125}$ & $D_{.003125}$ & $D_{.00078125}$\\
\hline
$(6,6)$ & $.00973$ & $-.05290$ & $-.01575$ & $.00874$ & $.02441$\\
$(5,7)$ & $-.03528$ & $-.07039$ & $-.02664$ & $.00189$ & $.02007$\\
$(7,5)$ & $.01688$ & $-.03145$ & $-.00231$ & $.01719$ & $.02973$
\end{tabular}
\end{center}

**box.py** obtains $S$ by sine iteration, applying $(-\Delta+2)^{-1}$ to $3S-S^3$. Derivatives of the sine expansion give $a,c$. A change of variables quadratic at the endpoint is used for $A$. The linear response and the two-component stationary equations use tensor products of Gauss–Lobatto elements on graded meshes. The degrees used for the latter are seven and nine, with a separate degree-eight response calculation. At stationarity the energy is minus the integrated fourth-degree part by amplitude variation; the discrete version is used with a check of that identity.

Only the sorted absolute values of continuum fields would be needed in (1). Tiny negative values occur in numerical tails. More fundamentally, a discrete critical point need not give the minimum in the problem. Subtracting three larger terms amplifies discretization error. At the smallest $\delta$ the two degrees differ in the scaled result by up to $0.0052$.

If one assumes a next term proportional to $\delta^3$ in energy, the quotient would have a correction proportional to $\delta^{1/3}$. A linear extrapolation in that variable using the last two degree-nine results gives $0.05110,0.05103,0.05106$ respectively. The assumed next term is **not** proved. The close agreement is a reason to investigate the limit, not an estimate with five-digit accuracy.

\newpage

# 15. A local diagnostic at an endpoint

The scale on page 2 leads formally to a problem in coordinates $X,Y>0$, measured in units of $\delta^{2/3}c^{-1/3}$. Using amplitude unit $\delta^{4/3}c^{1/3}$ the outer field becomes $XY$ to leading order. The harmonic linear correction on page 3 becomes
$$
 Z_*(X,Y)=\ell\sqrt{\sqrt{X^2+Y^2}-X}.
$$
For a second numerical experiment write the fields as $XY+h,v$ in $(0,R)^2$. Drop the lower-order potentials, keep the interaction and subtract the two previously counted costs. This gives the diagnostic
$$
\begin{aligned}
 &\frac12\int_{(0,R)^2}
 (|\nabla h|^2+|\nabla v|^2+(XY+h)^2v^2)
 -\int_0^R Y h(0,Y)\,dY\\
 &\hspace{20mm}
 +\frac{4\ell}{15}R^{5/2}
 -\frac{\ell^2}{2}R\,\operatorname{arsinh}(1).
\end{aligned}
$$
The edge term follows from integration by parts against the harmonic product. The last two terms use $-m\int_0^R Y^{3/2}dY$ and $-\frac12\int|\nabla Z_*|^2$ respectively, since $|\nabla Z_*|^2=\ell^2/(2r)$.

**corner.py** takes $h=v=0$ on the bottom, $h=v$ on the left, and approximate outer data on top and right. On top they are $Z_*+\sqrt Y(U(t)-t-\ell)$ and $\sqrt Y V(t)$, $t=X\sqrt Y$, truncating the layer corrections at $t=9$ and using **profile1d.py**. The right edge just uses $Z_*,0$.

\begin{center}
\begin{tabular}{c|ccccc}
$R$ & 4 & 8 & 16 & 32 & 64\\\hline
Degree 9 & .055495 & .053588 & .052736 & .052262 & .051961
\end{tabular}
\end{center}

This is a different boundary value computation using the same element routines. The outer data are artificial. Neither convergence of this quantity nor its equality in the limit to (2) is assumed in the proofs.

\newpage

# 16. Literature and scope of the question

1. B. Van Schaeybroeck, P. Navez and J. O. Indekeu, [Interface potential and line tension for Bose-Einstein condensate mixtures near a hard wall](https://doi.org/10.1103/PhysRevA.105.053309), [preprint](https://arxiv.org/abs/2201.04871v1), (1)–(3) and Section VII. They discuss the neutral angle below (44). Their conjectural interpolation concerns a specified exponential interface potential. We ask a finite-box question about the full fields, with no such effective potential. Our results neither verify nor disprove their interpolation.

2. [Berestycki, Terracini, Wang and Wei](https://arxiv.org/abs/1204.1038v1), (1.11) and Theorem 1.1, give the one-dimensional uniqueness up to scaling and translation used on page 5. Their open questions about entire solutions concern a different domain.

3. [Aftalion and Sourdis](https://arxiv.org/abs/1509.08328v2), Proposition 1.1, Theorem 1.1 and Corollary 1.1, describe the inner profile, matching and the tension of the planar interface. Compare the potential in (1.24), equal to ours up to an additive constant. They normalize the limiting slope to $1/\sqrt2$; we use slope one. See also [Goldman and Merlet](https://arxiv.org/abs/1505.07234v3), Section 4.4, Proposition 4.9 on the strong-segregation scale.

4. [Kowalczyk, Pistoia and Vaira](https://arxiv.org/abs/2201.07860v2), (1.7)–(1.8), Theorem 1.1 and Remark 1.2, treat a regular closed interface in the interior. See also [Sourdis](https://arxiv.org/abs/2405.16667v1) on linear estimates in general domains and [Sourdis](https://arxiv.org/abs/2506.05299v2) on the inner linear equation. Here the limiting slope vanishes at the wall, and the question is about an energy minimum including those points.

## The remaining issue

A proof of (2) would need both signs of the energy estimate through the endpoint scale, with an error smaller than $\delta^{8/3}$. Page 9 loses quantitative control well before that scale. The trial on pages 10–12 spends an undetermined amount of energy there. Changing an arbitrary cutoff in that trial cannot identify a physical coefficient. We found no resolution of (2) in the related work.
