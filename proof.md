# Long echoes in a spherical room

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A new design question and partial results for review.

## 1. Can a design with an axis always do as well?

In a spherical enclosure a Lambertian reflection sends the next hit to a uniform point on the wall. The mean energy after a given number of collisions is therefore particularly simple. But the time between two collisions depends on both positions. A coating can favor long surviving paths even at a fixed average reflectivity.

We ask whether an axisymmetric coating can always attain the **slowest exponential energy decay in time**. Allow measurable reflectivity values between zero and one. We prove the following for this ideal ray model:

* All optimal coatings have antipodal symmetry. For mean reflectivity $q$ above a critical $q_c\simeq0.307829$, only the uniform coating is optimal.
* At $q_c$ we classify all optimizers. Just below it, all optimizers are axisymmetric and unique up to rotation. We obtain a noninteger correction exponent for the best decay rate and a weak limit for the coatings.
* As $q\downarrow0$, a pair of opposite caps is asymptotically optimal in decay rate, and normalized optimal reflectivity concentrates at an antipodal pair up to rotations.

The two ends do not settle the question for all $q$. Even exact antipodal symmetry allows patterns with no axis. No assertion is made here about the optimal design for wave acoustics or specular reflection.

\newpage

## 2. Model and question

Set sound speed and sphere radius to one. Write $\sigma$ for probability area on $S^2$ and $d(x,y)=|x-y|$ for the straight chord. With no interior loss, reflect an energy fraction $a(x)$ at a wall hit and absorb the rest. The outgoing direction is redrawn with density $\cos\theta/\pi$ per steradian about the inward normal, independent of incidence. See [1, §II.A] and [2, (4)]. This is geometrical energy transport, without interference.

Let $0<q<1$ and take all measurable $0\le a\le1$ with $\int a\,d\sigma=q$. On $L^2(d\sigma)$ define
$$
 K_s f(x)=\int e^{s d(x,y)} f(y)\,d\sigma(y).
$$
Let $\rho(s,a)$ be the largest eigenvalue of the symmetric operator $\sqrt a K_s\sqrt a$, with functions beside an operator denoting multiplication. Define $s(a)>0$ by
$$
 \rho(s(a),a)=1 .
$$
Sections 3–4 justify this definition and identify the physical decay exponent.

**Problem.** For every $0<q<1$ is
$$
 s_{\rm all}(q)=\min_a s(a)
 \quad\text{equal to}\quad
 s_{\rm ax}(q)=\min_{a(x)=h(e\cdot x)}s(a) ?
$$
The same constraints apply on both sides. The axis $e$ is any unit vector and equality of coatings is up to null sets. The profile $h$ can be discontinuous and need not be monotone. A negative answer requires one strict gap against **all** such profiles. Comparing with a constant or a pair of caps alone does not suffice.

\newpage

## 3. Collision chain and positive operator

For a ray from $x$ to $y$, both normal cosines are $d(x,y)/2$. Multiplying the outgoing density by the subtended solid angle gives $dS_y/(4\pi)=d\sigma(y)$. Thus the collision chain, extended past absorption, has independent uniform destinations.

It is convenient to work on $L^2(a\,d\sigma)$ with
$$
 T_{s,a} f=K_s(af).
$$
The isometry $f\mapsto\sqrt a f$ identifies this with the operator of §2 on the support in measure of $a$; the latter vanishes on the complement. The kernel relative to $a\,d\sigma$ is bounded, symmetric and strictly positive. Compactness follows from square integrability. Its positive top eigenvalue has a positive eigenfunction: the constant trial gives a positive value, and taking the absolute value improves any sign-changing real maximizer strictly. Simplicity follows by orthogonality. The same absolute-value inequality bounds all eigenvalues in modulus by the top one.

Extend the top eigenfunction $\phi$ continuously to the entire sphere using the equation, normalizing $\int a\phi=1$. Hereafter integrals without a measure on the sphere use $\sigma$. For $s\ge0$,
$$
 1\le \rho(s,a)\phi=K_s(a\phi)\le e^{2s}.
$$
At zero $\rho=q$. The Rayleigh principle gives continuity and strict increase in $s$ by testing the larger kernel on the previous top eigenfunction. Growth is unbounded by testing the constant on two separated sets of positive $a\,d\sigma$ measure. Hence there is a unique positive root.

\newpage

## 4. Why this is the late decay exponent

Launch at a fixed wall point $X_0$ just after reflection, with unit energy. Let $X_j$ be the independent subsequent destinations and $S_n$ the accumulated chord length through $X_n$. Put $\tau(t)=\min\{n\ge1:S_n>t\}$. The expected energy remaining is
$$
 U(t)=\mathbb E\prod_{j=1}^{\tau(t)-1}a(X_j).
$$
At $s=s(a)$ the transition law
$$
 e^{s d(x,y)}a(y)\phi(y)\,d\sigma(y)/\phi(x)
$$
is a probability law. Under both the original and this tilted chain the crossing times are finite almost surely. Indeed the tilted density is uniformly bounded, so some fixed small chord length is exceeded with conditional probability at least one half at every step. Iterating yields infinitely many such steps.

Multiplying the transitions and summing separately over $\tau(t)=n$ gives
$$
 \mathbb E\prod_{j=1}^{\tau(t)}a(X_j)
 =\mathbb E_{\rm tilt}\left[e^{-s S_{\tau(t)}}
             \frac{\phi(X_0)}{\phi(X_{\tau(t)})}\right].
$$
Since the overshoot is at most two and $\phi$ is bounded away from zero, this is comparable to $e^{-st}$ uniformly in $X_0$. It is a lower bound for $U(t)$. For an upper bound use the left side with $\tau(t-2)$ instead, since $S_{\tau(t-2)}\le t$ for $t\ge2$. Thus
$$
 -\lim_{t\to\infty}t^{-1}\log U(t)=s(a).
$$
This proof neither divides by possibly zero reflectivities nor approximates successive flight times by an independent renewal law.

\newpage

## 5. Existence and binary materials

If $a_j\to a$ weak star in $L^\infty$, $\int a>0$, and $s_j\to s\ge0$, the normalized eigenfunctions of §3 are uniformly bounded and equicontinuous: $\rho_j\ge\int a_j$ and the kernels have a common Lipschitz bound. From any subsequence extract a uniform limit, also taking a limit of $\rho_j$. Passing to the equation and normalization gives the unique positive pair for $s,a$. Thus both the eigenvalue and eigenfunction converge. Bracketing the positive root from either side proves continuity of $s(a)$.

The constraints at fixed $q$ are weak star compact and sequentially compact by separability of $L^1$. For the axial comparison fix the north axis by rotation; invariance under rotations fixing that axis is a closed constraint. Both minima exist.

Write $s_q=s_{\rm all}(q)$. It is nonincreasing in $q$: a coating at larger mean can be obtained by increasing $a$ pointwise, increasing the positive kernel in §2. It is continuous on $(0,1)$ by the same compactness and by approximating any coating with nearby means through mixtures with 0 or 1.

**Two materials.** Replacing either minimum by the infimum over binary coatings ($a=0$ or 1) in its class gives the same value. Partition the wall into small cells, and in each choose a subset of area equal to the integral of $a$ there, using consistent measure units. Integrals against continuous tests converge, hence also against $L^1$ tests by uniform boundedness. For axial profiles use intervals of $e\cdot x$, with uniform probability density $1/2$, and apply this argument to azimuthally averaged tests. This establishes equality of infima, not binary attainment.

\newpage

## 6. Constraints at an optimum

At $s=s_q$ the maximum over coatings of $\rho(s,a)$ is 1. Thus, for every admissible $a$ and real $f$,
$$
 \langle af,K_s(af)\rangle\le \int af^2. \tag{1}
$$
For any optimal $a$ put $g=a\phi$, with $\int g=1$, so $\phi=K_sg$. Equality holds in (1) at $f=\phi$. In particular
$$
 \langle g,K_sg\rangle=\int a\phi^2\ge1/q. \tag{2}
$$
Conversely any density $p\ge0$, $\int p=1$, $qp\le1$ satisfies $\langle p,K_s p\rangle\le1/q$ by testing (1) with $a=qp$ and $f=1/q$.

In (1) hold $f=\phi$ fixed and perturb $a$ toward any admissible $a'$ at the same mean. The derivative of the left side minus the right at zero is $\int(a'-a)\phi^2\le0$. Thus $a$ maximizes the linear integral against $\phi^2$. Taking a quantile of the positive function $\phi$ gives a level $\alpha$ with
$$
 F=\phi-\alpha,\qquad
 a=1\text{ on }\{F>0\},\quad a=0\text{ on }\{F<0\}. \tag{3}
$$
Indeed filling the strict upper set first and completing the mass on the level set maximizes the integral, strictly beating any violation on positive measure. We can choose $\min\phi\le\alpha\le\max\phi$.

In particular $g$ is ordered by $\phi$: at a larger value of $\phi$ the value of $g$ cannot be smaller. Values at a tie may vary.

\newpage

## 7. Harmonic signs at all frequencies

Let $P_j$ be the Legendre polynomial normalized by $P_j(1)=1$. With our probability measure the Funk–Hecke eigenvalues of $K_s$ on degree $j$ are
$$
 L_j(s)=\frac12\int_{-1}^1 e^{s\sqrt{2-2t}}P_j(t)\,dt
       =\frac12\int_0^2 r e^{sr}P_j(1-r^2/2)\,dr.
$$
For $s>0$, $r=\sqrt{2-2t}$ and $u=sr$, define polynomials $B_j$ by
$$
 \partial_t^j e^{sr}=-s e^u r^{1-2j}B_j(u),\qquad j\ge1.
$$
Differentiation gives $B_1=1$ and $B_{j+1}=(2j-1-u)B_j-uB_j'$. The explicit form
$$
 B_j(u)=\frac1{(j-1)!}\int_0^\infty e^{-v}v^{j-1}(v/2-u)^{j-1}\,dv
$$
follows by expanding: the coefficient of $(-u)^k$ is
$(2j-2-k)!/[k!(j-1-k)!\,2^{j-1-k}]$, which satisfies the recurrence.

For every odd $j$, $B_j(u)>0$. Rodrigues' formula integrates $\partial_t^j e^{sr}$ against $(1-t^2)^j/(2^{j+1}j!)$ to give $L_j$. The boundary terms vanish: near 1 the derivative of order $i\ge1$ is $O((1-t)^{1/2-i})$, paired with a zero of order at least $i+1$ in the boundary terms. Hence **all odd eigenvalues are strictly negative for every $s>0$**.

\newpage

## 8. A uniform tail bound up to $s=1$

The coefficients in §7 give $B_2=1-u$ and, for $j\ge2$,
$$
 B_j'+B_j=-uB_{j-1},\qquad
 B_{j+1}=(2j-1)B_j+u^2 B_{j-1}.
$$
On $[0,2]$, $B_3=3-3u+u^2\ge3/4$ and $B_4=15-15u+6u^2-u^3\ge1$ (decreasing). Therefore for $j\ge3$,
$$
 \frac1{15}\le\frac{e^u B_j(u)}{(2j-3)!!}\le8 .
$$
For the lower bound propagate the ratios without $e^u$ by the second recurrence. For the upper bound use $B_3\le3$, and for $j\ge4$ the first recurrence shows $e^uB_j$ decreases from $(2j-3)!!$.

Compare derivatives in Rodrigues' formula with those of $r$ itself, given by $-r^{1-2j}(2j-3)!!$. For $0<s\le1$ and $j\ge3$ this yields
$$
 \frac{s}{15}D_j\le-L_j(s)\le8sD_j,\qquad
 D_j=\frac4{(2j-1)(2j+1)(2j+3)}. \tag{4}
$$
Here $-D_j$ is the coefficient of $r$, a case of
$$
 M_{k,j}=\frac12\int_0^2 r^{k+1}P_j(1-r^2/2)dr
 =\frac{2^{k+1}}{k+2}\prod_{i=0}^{j-1}\frac{2i-k}{k+4+2i}.
$$
Substitute $r^2/4=y$ and integrate by parts using the shifted Rodrigues formula, then the beta integral ($k\ge0$).

\newpage

## 9. The exact transition and the uniform side

In $L_2(s)=\sum_{k\ge0}M_{k,2}s^k/k!$, the linear term is negative, the constant and quadratic terms vanish and every higher coefficient is positive. Thus $L_2(s)/s$ increases strictly with positive derivative on $s>0$ and has a unique zero $s_c$. Put
$$
 q_c=1/L_0(s_c).
$$
The rational checks in §20 give $0.83070<s_c<0.83071$ and $0.30782<q_c<0.30784<1/3$.

For a constant coating $a=q$, the root is $s_0$ given by $qL_0(s_0)=1$. When $q\ge q_c$, every nonconstant degree has nonpositive coefficient at $s_0$ by §§7–8. For every $a,f$,
$$
 \langle af,K_{s_0}(af)\rangle
 \le L_0(s_0)(\int af)^2\le\int af^2 .
$$
Hence $s_q=s_0$. At equality for the positive eigenfunction one needs $f$ constant on the reflecting portion and $af$ supported spectrally on degree zero and any null modes. This proves uniqueness of the uniform coating above $q_c$. At $q_c$ all optimizers are exactly
$$
 a=q_c\,x^{\mathsf T}M x,\qquad
 M=M^{\mathsf T}\ge0,\quad {\rm tr}\,M=3 .
$$
Indeed degree zero plus degree two is a quadratic form on the sphere, and $3q_c<1$ ensures admissibility. Conversely such a form attains equality for constant $f$.

For $q<q_c$, at $s_0$ the trial density $3x_3^2$ has energy $L_0(s_0)+4L_2(s_0)/5>1/q$. Its coating $3q x_3^2$ beats uniform strictly.

\newpage

## 10. Symmetry reductions and the limiting optimizer

Write $g_j$ for degree projections. For any orthogonal transformation $R$, the rotated functions $g^R,\phi^R$ obey the same ordering rule (3) with the same level. In particular
$$
 \langle g-g^R,K_s(g-g^R)\rangle
 =\int(g-g^R)(\phi-\phi^R)\ge0. \tag{5}
$$
At the antipodal map only odd modes survive, so §7 forces equality of $g$ and $g^R$. Then $a=g/\phi$ is antipodally symmetric as well. When $s\le1$, every transformation preserving $g_2$ preserves $g$ by the same argument and (4).

Take $q\uparrow q_c$ from below. By §5, $s=s_q\to s_c$. Also $s>s_c$: at $s_c$ the bound of §9 gives $\rho\le q/q_c<1$. Put $\delta=L_2(s)>0$. With $s<1$ and $p_*=3x_3^2$, (1)–(2) imply
$$
 L_0+\tfrac45\delta\ \le\ 1/q
 \ \le\ L_0+\delta\|g_2\|_2^2-\mathcal E,\qquad
 \mathcal E=\sum_{j\ge3}(-L_j)\|g_j\|_2^2 . \tag{6}
$$
Here $\|p_*-1\|_2^2=4/5$. Since $g$ is uniformly bounded, (6) and the simple crossing imply $\delta\asymp s-s_c\asymp q_c-q$.

Every weak limit of $g$ is an optimal density $x^{\mathsf T}Mx$ from §9 by compactness. Its squared degree-two norm is at least $4/5$ by (6), and equals $2({\rm tr}(M^2)-3)/15$ by spherical integration. Thus $M$ has rank one. After rotations $g$ converges weakly to $p_*$, $\phi$ uniformly to $1/q_c$, and $a$ weak star to $q_cp_*$.

\newpage

## 11. Positivity forces an equatorial correction

For these and subsequent estimates constants are uniform for $q$ sufficiently close to $q_c$ from below. Use Sobolev norms on the sphere with squared degree weights $(1+j(j+1))^r$ in $H^r$. Put $z=x_3$ and diagonalize
$$
 p=1+g_2=3z^2+A(3z^2-1)+B(x_1^2-x_2^2)
$$
with $B\ge0$, the largest eigenvalue in the $z$ direction. Both parameters tend to zero. Let $d_0=A+B$, the negative of the smallest eigenvalue. By (6),
$$
 0\le\|g_2\|^2-4/5=(8A+4A^2)/5+4B^2/15 .
$$
Consequently $d_0\ge0$ (a nonnegative form permits at most $4/5$), and $|A|+B=O(d_0)$: when $A<0$, $|A|=O(B^2)$. For $u=g-p$,
$$
 \|u\|_{H^{-3/2}}^2\asymp\mathcal E\le C\delta d_0 . \tag{7}
$$

If $d_0>0$, write $w=\sqrt{d_0}$. On a rectangle of fixed small azimuthal width around the $x_2$ axis and $|z|<c_0 w$, $p\le-d_0/2$, by the displayed diagonal form for sufficiently small fixed widths. A nonnegative smooth test bump of height one scaled to this rectangle has integral comparable to $w$ and $H^{3/2}$ norm $O(w^{-1})$ by interpolation of $H^1,H^2$. Since $g\ge0$, testing $u$ gives $\|u\|_{H^{-3/2}}\gtrsim d_0 w^2=d_0^2$.

Thus (7) gives $d_0=O(\delta^{1/3})$ and $\mathcal E=O(\delta^{4/3})$.

\newpage

## 12. The first nonlinear correction is real

In fact, with $s=s_q$ and $\delta=L_2(s)$,
$$
 1/q=L_0(s)+\tfrac45\delta+\Theta(\delta^{4/3}). \tag{8}
$$
The upper estimate follows from §§10–11. For the lower take $a_0>0$ small, $w=\sqrt{a_0}$ and construct a density
$$
 p_{\rm tr}=3z^2+a_0(3z^2-1)+v(z),\qquad
 v=a_0(\mathbf1_{|z|\le w}-\mathbf1_{w<|z|\le2w}).
$$
It has mass one, is nonnegative even on the subtracted strips, and $qp_{\rm tr}\le1$ by $3q_c<1$ and smallness. Also $\int vP_2(z)=-3w^5$, so its squared degree-two norm is $4/5+8a_0/5+O(a_0^2)$.

The first two successive primitives of $v$ in $z$, taken from $-1$, are supported on $[-2w,2w]$ by its zero mass and first moment. Their $L^2$ norms are $O(a_0w^{3/2})$ and $O(a_0w^{5/2})$. Integration by parts against tests gives the same bounds for $v$ in $H^{-1},H^{-2}$ respectively: area in the equatorial chart is constant times $dz$ times azimuthal measure. Interpolation yields $\|v\|_{H^{-3/2}}^2=O(a_0^2 w^4)$.

By (4) the higher-mode cost is therefore at most $Ca_0^4$. Take $a_0=\eta\delta^{1/3}$ with a sufficiently small fixed $\eta>0$. The positive linear gain beats this cost by at least a positive multiple of $\delta^{4/3}$. Testing as in §6 proves (8).

\newpage

## 13. The threshold function near the transition

Use $F$ from (3), $F_+=\max(F,0)$ and $F_-=\max(-F,0)$. From (7) and the diagonal form of §11,
$$
 \int (g-p_*)F=\delta\langle g_2,g_2-(p_*-1)\rangle
                  -\mathcal E\ \le C\delta^{4/3}.
$$
The integrand is nonnegative: where $F>0$, $g=\phi$ is uniformly larger than 3 by §10 and $1/q_c>3$; where $F<0$, $g=0$. Thus
$$
 \int F_+ +\int z^2 F_-=O(\delta^{4/3}).
$$
But $\int P_2(z) F=2(1+A)\delta/5$. Expanding $P_2(z)=(3z^2-1)/2$ gives
$$
 \int F_-=\tfrac45\delta+O(\delta^{4/3}). \tag{9}
$$

Finally, (4) maps the high harmonics of $g$ from $H^{-3/2}$ to $H^{3/2}$ with a bounded operator norm. The degree-two part of $F$ is $\delta g_2$ and its mean is $O(\delta)$ by (9). Hence
$$
 \|F\|_{H^{3/2}}\le C\delta^{2/3}. \tag{10}
$$
The one-sided mass estimates are quantitative. Uniform convergence of $\phi$ alone would give no information on the location or angular distribution of the negative part. We use (10) for $F$ itself; taking positive parts at this Sobolev index need not preserve the estimate.

\newpage

## 14. The deficit cannot hide at four meridians

Use azimuth $\theta$ and $T=(1-z^2)\sin(2\theta)=2x_1x_2$. We claim
$$
 \int T^2 F\le-c\delta\qquad(c>0). \tag{11}
$$
By (9) and the $z^2$ estimate, for $w=\delta^{1/6}$ the band $|z|\le Mw$ carries at least $\delta/2$ of $F_-$ if $M$ is fixed large enough. Remove azimuths with $|\sin(2\theta)|<\eta$. This removed set within the band has area $O(Mw\eta)$.

For detail, multiply $F$ by a fixed smooth cutoff in $z$ equal to one near the equator and supported in $|z|<1/2$, extending by zero to the infinite cylinder. Call the result $f$. It has $L^1$ norm $O(\delta)$ and $H^{3/2}$ norm $O(\delta^{2/3})$ by chart bounds (interpolate between orders one and two). Convolve only in $z$ with an even smooth probability bump of width $Lw$, obtaining $f_L$.

The integral of $|f_L|$ over the **whole band** is $O(M\delta/L)$ by the kernel supremum. The Fourier multiplier for $f-f_L$ is bounded by $C\min(1,|Lw\xi|^2)\le C|Lw\xi|^{3/2}$, with $\xi$ dual to $z$. Thus on the removed set its absolute integral is at most
$$
 C(Mw\eta)^{1/2}(Lw)^{3/2}\delta^{2/3}
 =C M^{1/2}\eta^{1/2}L^{3/2}\delta .
$$
Fix $L$ large and then $\eta$ small. At least $\delta/4$ of $F_-$ remains where $|T|\ge\eta/2$. Since $\int F_+=o(\delta)$, (11) follows.

\newpage

## 15. Exact axial symmetry on an interval

Let $D$ now denote the azimuthal derivative. The degree-two part of $Dg$ is $-2BT$. Apply (5) to rotations through angle $h$ around the third axis. By (4) the $H^{-3/2}$ norm squared of the high-mode difference is bounded by $C\delta$ times the squared $L^2$ norm of the degree-two difference. Divide by $h^2$ and let $h\to0$. Difference quotients converge in $H^{-1}$ for $L^2$ functions by smooth approximation and the bounded derivative into $H^{-1}$. Hence
$$
 \|Dg+2BT\|_{H^{-3/2}}\le C\sqrt\delta\,B,\qquad
 \|D\phi\|_{H^{3/2}}\le C\sqrt\delta\,B . \tag{12}
$$
The second estimate uses commutation with $K_s$ and (4).

The threshold rule gives the distributional identity
$$
 F Dg=F_+D\phi .
$$
Indeed $Fg=\alpha F_++F_+^2$. Differentiate and subtract $gDF$, using $DF=0$ almost everywhere on the zero set. This product rule is valid since $F$ is Lipschitz by the integral kernel and $g$ is bounded. In particular it includes possible jumps of $g$.

Pair $Dg$ with $FT$. Multiplication by smooth $T$ is bounded on $H^{3/2}$. By (10), (12) and the identity,
$$
 2B\left|\int T^2F\right|
 \le C\sqrt\delta\, B\|F\|_{H^{3/2}}
 \le C B\,\delta^{7/6}.
$$
This contradicts (11) for small $\delta$ unless $B=0$. Thus $g_2$ has an axis of symmetry. By (5) the entire coating has that axis.

\newpage

## 16. Uniqueness modulo rotation near onset

Take two optimizing pairs $(a_i,g^{(i)})$ at the same $q$ in the interval of §15, and align the axes. Put $h=g^{(1)}-g^{(2)}$ and $\psi=\phi_1-\phi_2=K_s h$. The linear test in §6 gives
$$
 2\langle h,\psi\rangle
 =\int (a_1+a_2)\psi^2+\int(a_1-a_2)(\phi_1^2-\phi_2^2)\ge0.
$$
This works even if the two thresholds are different. Label the pairs so $b=A_1-A_2\ge0$ in §11. Thus $h_2=2bP_2(z)$ and, as for (12),
$$
 \|h-h_2\|_{H^{-3/2}}+\|\psi\|_{H^{3/2}}\le C\sqrt\delta\,b .
$$
Consequently
$$
 \int h F_2=\tfrac45 b(1+A_2)\delta+O(b\delta^{7/6}),
$$
where $F_2=\phi_2-\alpha_2$ here denotes the second threshold function. This uses (10) and the exact $P_2$ projection in §13.

On $\{F_2<0\}$ we have $h\ge0$, while on $\{F_2>0\}$ we have $h\le\psi$. Therefore
$$
 \int hF_2\le\|\psi\|_2\|F_2\|_2\le C b\delta^{7/6}.
$$
It follows that $b=0$, whence $h=0$ and $a_1=a_2$ almost everywhere. The interval obtained by this proof has no specified numerical width. In particular we do not infer axial optimality at $q=1/4$ from it.

\newpage

## 17. The limit of very little reflecting material

For small $q$ define $S(q)=\tfrac12\log(2/q)$. We claim
$$
 s_q=S(q)+o(1),\qquad s_{\rm ax}(q)=S(q)+o(1).
$$
Take the binary coating on $|z|\ge1-q$, two opposite caps of total area fraction $q$. Chords crossing between caps have length at least $2(1-q)$. The constant trial in $L^2(a\,d\sigma)$ gives $\rho\ge(q/2)e^{2s(1-q)}$, so $s_{\rm ax}\le S(q)/(1-q)$.

For an optimizer, the reflecting measure $a\,d\sigma$ is even by §10. For each $x$ at most half its mass lies where $d(x,y)>\sqrt2$. Taking the maximum of the positive eigenfunction in the eigenvalue equation gives
$$
 1\le(q/2)\big(e^{2s_q}+e^{\sqrt2 s_q}\big).
$$
Because $qe^{2s_q}\ge1$, $s_q\to\infty$ and this gives the matching estimate.

In fact choose $x_q$ where $\phi$ attains its maximum. At this point the row integral divided by $q e^{2s_q}$ is at least $1/(qe^{2s_q})\to1/2$. The part with $d\le\sqrt2$ vanishes after division. For any fixed small $\epsilon>0$, the part with $\sqrt2<d\le2-\epsilon$ is bounded by $e^{-\epsilon s_q}$. Thus asymptotically half the probability mass of $a\,d\sigma/q$ lies in every fixed neighborhood of $-x_q$. Evenness gives the other half at $x_q$. This concentration result does not imply exact axial symmetry at small positive $q$.

\newpage

## 18. A finite comparison at one quarter

Set $q=1/4$. A uniform coating gives $s(a)>0.968$ because $L_0(0.968)<3.996$. Two opposite fully reflecting caps, given by $|z|\ge3/4$ with the rest absorbing, give $s(a)<0.965$.

To verify the second claim take $s=0.965$ and $p=4a$. The constant trial has Rayleigh quotient $\langle p,K_s p\rangle/4$. The density $p$ is even and axial, with
$$
 \int pP_2=21/32,\qquad
 N=\|p_2\|^2=5(21/32)^2=2205/1024.
$$
The squared norm of the remaining modes of degree at least four is $3-N$ since $\int p^2=4$. The rational coefficient test gives $L_4,L_6>-1/50$, and $8 D_8<1/50$ covers the rest by (4). Therefore
$$
 \langle p,K_s p\rangle
 \ge L_0+N L_2-(3-N)/50>4.003 .
$$
The script caps.py verifies the strict comparisons without using a floating eigenvalue computation.

For perspective, these two walls have identical expected energy $q^n$ after each fixed number $n$ of collisions by independent uniform hits. Their long-time decay exponents differ. The strict comparison is useful for testing proposed models but does not bound the performance of every axial coating from above.

\newpage

## 19. How to certify an axial gap

Here is one finite reduction with an explicit error. Fix $s>0$. Partition $[-1,1]$ into latitude intervals $I_i$ with maximum meridian angular width $\epsilon$. Let $z_i$ be sample heights therein. For axial coatings define masses
$$
 0\le m_i\le |I_i|/2,\qquad \sum m_i=q .
$$
Replace the height of each point by $z_i$, keeping longitude. Each point moves by at most $\epsilon$ in chord distance. The new kernel lies between $e^{-2s\epsilon}$ and $e^{2s\epsilon}$ times the old one pointwise. Positive Rayleigh maximizers give the same comparison of largest eigenvalues.

By rotation invariance and simplicity, the positive eigenfunction for the replacement is axial and constant within each band on the reflecting measure. Thus the replacement eigenvalue is the top eigenvalue of
$$
 M_{ij}=\sqrt{m_i m_j}\int_0^{2\pi}
 e^{s d(x(z_i,0),x(z_j,\theta))}\frac{d\theta}{2\pi},
$$
where $x(z,\theta)$ has height $z$ and azimuth $\theta$. Ignore zero masses. All feasible masses can be realized. The resulting finite maximum brackets the true axial maximum of $\rho$ within the factors just given.

For example, use angular interval sums, subdivide the mass polytope and upper-bound entries by nonnegative upper endpoints on each box. This converges by continuity at fixed mesh, including at zero. If a nonaxial coating has $\rho>1$ while the axial upper bound is below 1 at the same $s,q$, the gap is proved. A lower bound for the witness can use any nonnegative Rayleigh test with a controlled integration error. This reduction is not an assertion that a gap exists.

\newpage

## 20. Computations and sources

For the rational tests expand $L_j$ through power 42 using $M_{k,j}$ in §8. Since $|P_j|\le1$ on the interval, an error bound for $0<s\le1$ is
$$
 \frac{(2s)^{43}}{43!}\frac{1}{1-2s/44}.
$$
The verifier threshold.py brackets the zero of $L_2$ by signs and then $q_c$ by monotonicity of $L_0$. Independent quadrature gives the same digits. The scripts test the analytic constants, not the proofs of symmetry, uniqueness or compactness.

**References and scope**

[1] T. Hanyu, [Statistical foundations of revised reverberation theory for a diffuse sound field in a room](https://arxiv.org/abs/2610.21826v4), §II.A–C. Motivation for the finite-speed collision model and the distinction between a position-dependent absorption probability and its average. Here we start just after a wall reflection, with no independent-interval assumption.

[2] F. Comets, S. Popov, G. M. Schütz and M. Vachkovskaia, [Billiards in a general domain with random reflections](https://arxiv.org/abs/math/0612799v4), Eq. (4) and the cosine-law kernel. The sphere simplifies this kernel to the uniform distribution.

[3] M. Scerbo et al., [Modeling nonuniform energy decay through the modal decomposition of acoustic radiance transfer](https://arxiv.org/abs/2412.04534v3), IEEE TASLP (2025). Delay and propagation modes in a discrete transport setting. Our operator acts directly on the continuous wall.

These sources motivate transport and decay. The comparison of optimal general and axial coatings and the partial results here are proposed for review. This is distinct from [PC-90951](https://github.com/OpenRSI-Foundation/physics-commons/issues/8520), which varies the room shape and asks about the variance of two flights with mixed reflection.
