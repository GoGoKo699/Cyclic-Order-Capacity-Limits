# Exact finite-order boundary under unobserved dephasing

Let $`d\ge2`$ be the target dimension and $`N\ge1`$ the number of independent completely depolarizing slots. Use the uniform superposition of cyclic orders and keep the receiver's complete target and controller output. The controller undergoes the physical dephasing channel $`\mathcal D_v=v\,\mathrm{id}+(1-v)\Delta_C`$ with an inaccessible noise record, as specified in [the channel model for unobserved dephasing](unobserved_dephasing.md#1-physical-channel-and-noise-placement). Write $`D=d^2`$ and $`K=D-1`$.

## The finite-order theorem

The uniform-controller channel is antidegradable exactly when

```math
\sqrt{1+v(N-1)}\le K+\sqrt{D(1-v)(N-1)}.
```

Equality is included. In this region, the unassisted quantum and standard private capacities vanish. The same conclusion applies to arbitrary fixed controller preparations independent of the entire encoded target and reference, including correlated controllers across disjoint devices with independent noise. This follows from the [receiver simulation](unobserved_dephasing.md#6-arbitrary-controllers-ancillas-and-correlated-preparations), which preserves antidegradability under postprocessing. Above the boundary, the uniform-controller channel has no antidegrading map. Its capacities there remain undetermined by this test.

At $`v=1`$, the boundary gives $`N\le K^2`$. If $`v\le v_\infty=D/(D+1)`$, every finite $`N`$ is antidegradable. The finite-order theorem fills in the region between these [ideal](ideal_boundary.md) and [limiting](unobserved_dephasing.md#4-exact-antidegradability-of-the-limit) results.

## The flagged Choi weights

Use the normalized Choi convention and the lossless two-flag compression from [the noisy channel derivation](unobserved_dephasing.md#2-exact-binary-flag-channel). Let $`\Phi`$ denote the maximally entangled projector of rank one on reference and target, and write

```math
t=1+v(N-1),\qquad u=(1-v)(N-1).
```

With flag $`0`$ for the selected outcome and $`1`$ for its complement, the two Choi blocks are

```math
J_0=\frac{t\Phi+(I-\Phi)}{ND},\qquad
J_1=\frac{u\Phi+(N-1)(I-\Phi)}{ND}.
```

Let $`p=\operatorname{Tr}J_0=(t+K)/(ND)`$ be the selected-flag probability, and let $`a=t/(ND)`$ and $`b=u/(ND)`$ be the two unnormalized Bell weights. In particular, $`a+b=1/D`$. All these quantities describe the same complete channel.

It suffices to derive the exact extension condition when $`N>K^2`$ and $`v>v_\infty`$. If $`N\le K^2`$, the noisy channel is a mixture of the antidegradable ideal channel at the same $`N`$ and the channel at $`v=0`$, which has an input-independent output. In that range $`\sqrt t\le \sqrt N\le K`$. If $`v\le v_\infty`$, the [limiting extension and affine identity](unobserved_dephasing.md#5-every-finite-number-of-orders-below-the-same-visibility) guarantee antidegradability, and $`v(N-1)\le Du`$ gives $`\sqrt t\le 1+\sqrt{Du}`$. Thus the new inequality holds throughout both previously covered regions.

In the remaining region, $`p\le 1/D+K/(ND)\le 1/2`$. Put $`c=1/D`$. The other useful inequality is $`b/p\le c`$, since $`t+K-Du=D+(N-1)((D+1)v-D)>0`$.

## Bell overlap in a cross-flag sector

Antidegradability is equivalent to a [symmetric extension of the normalized Choi state](ideal_boundary.md#2-why-a-symmetric-choi-extension-is-the-right-criterion). Dephase both flags, average over receiver exchange, and twirl the quantum systems by $`\overline U_R\otimes U_{B_1}\otimes U_{B_2}`$. These operations preserve the required marginals. Let $`\Omega_{ij}`$ be the resulting subnormalized state in flag sector $`(i,j)`$.

On $`R B_1 B_2`$, set $`P_1=\Phi_{R B_1}\otimes I_{B_2}`$ and $`P_2=\Phi_{R B_2}\otimes I_{B_1}`$, with tensor factors placed in the specified register order. Define isometries by

```math
V_1|j\rangle=|\phi_d\rangle_{R B_1}|j\rangle_{B_2},\qquad
V_2|j\rangle=|\phi_d\rangle_{R B_2}|j\rangle_{B_1},
```

where $`|\phi_d\rangle`$ is the normalized maximally entangled vector. The identities $`V_1^\dagger V_2=I/d`$ and $`P_i=V_iV_i^\dagger`$ imply

```math
P_1P_2P_1=cP_1,\qquad
\|P_1+P_2\|_\infty=1+1/d.
```

In sector $`01`$, let $`r`$ be the normalized Bell weight at receiver 2, whose flag is $`1`$. The largest possible Bell weight at receiver 1 for $`0\le r\le c`$ is

```math
G(r)=\left(\sqrt{cr}+\sqrt{(1-c)(1-r)}\right)^2.
```

For the upper bound, purify the sector state to a vector $`|\psi\rangle`$, and let the projections act trivially on the purifying system. Splitting $`|\psi\rangle`$ into the image and kernel of $`P_2`$, and using the norms $`\|P_1P_2\|_\infty=\sqrt c`$ and $`\|P_1(I-P_2)\|_\infty=\sqrt{1-c}`$, gives $`\|P_1|\psi\rangle\|\le \sqrt{cr}+\sqrt{(1-c)(1-r)}`$.

For attainability, take any unit vector $`|j\rangle`$, write $`|e\rangle=V_1|j\rangle`$ and $`|f\rangle=V_2|j\rangle`$, and use the unit vector

```math
|\chi(r)\rangle=\sqrt r\,|f\rangle+
  \sqrt{\frac{1-r}{1-c}}\,\bigl(|e\rangle-\sqrt c\,|f\rangle\bigr).
```

Its Bell weights, in receiver order, are $`(G(r),r)`$. Twirling preserves both weights. If only a budget $`z\ge0`$ for receiver 2's Bell weight is given, the maximum for receiver 1 is $`F(z)=G(\min\{z,c\})`$. Indeed, $`G`$ increases to $`1`$ on $`[0,c]`$ and attaining $`r=c`$ realizes the largest weight permitted by a projector. The function $`F`$ is concave because $`G(r)=(1-c)+(2c-1)r+2\sqrt{c(1-c)r(1-r)}`$ is concave and the continuation is constant from its maximum.

## Allocate the two flags

Let $`y=\operatorname{Tr}\Omega_{01}=\operatorname{Tr}\Omega_{10}`$. The traces of $`\Omega_{00}`$ and $`\Omega_{11}`$ are $`p-y`$ and $`1-p-y`$ respectively, so $`0\le y\le p`$ in the remaining parameter region. In the equal-selected sector $`00`$, exchange symmetry and the norm of $`P_1+P_2`$ bound each receiver's normalized Bell weight by $`s=(1+1/d)/2`$. In sector $`01`$, the unnormalized Bell weight at receiver 2 is at most $`b`$, since the rest of its flag-$`1`$ Bell weight comes from the positive block $`\Omega_{11}`$. Consequently

```math
a\le s(p-y)+yF(b/y),
```

where the cross-sector contribution is zero at $`y=0`$.

The right-hand side is largest at $`y=p`$. To see this, take $`0<y_1\le y_2\le p`$ and apply concavity at $`b/y_2=(y_1/y_2)(b/y_1)+(1-y_1/y_2)0`$. It gives

```math
y_2\bigl(F(b/y_2)-s\bigr)
\ge y_1\bigl(F(b/y_1)-s\bigr)+(y_2-y_1)\bigl(F(0)-s\bigr).
```

The last term is nonnegative because $`F(0)=1-c\ge s`$ for $`d\ge2`$. At $`y=0`$ the same conclusion follows by continuity, since $`F`$ is bounded. With $`b/p\le c`$, the necessary condition becomes

```math
\frac ap\le G(b/p).
```

The condition is also sufficient. Set $`\Omega_{00}=0`$ and choose sector $`01`$ of trace $`p`$ with normalized weights $`(a/p,b/p)`$. At $`r=b/p`$, construct a state with weights $`(0,r)`$. The unit vector proportional to $`|f\rangle-\sqrt c\,|e\rangle`$ has weights $`(0,1-c)`$, and a unit vector in the common kernel has weights $`(0,0)`$. The common kernel has dimension $`d^3-2d>0`$, and $`r\le c\le1-c`$. Mix these two states to reach $`(0,r)`$, then mix with $`|\chi(r)\rangle\langle\chi(r)|`$ to reach $`(a/p,r)`$. Twirl and set $`\Omega_{10}`$ to the receiver swap of $`\Omega_{01}`$. Finally, choose $`\Omega_{11}`$ as the normalized projector onto the common kernel, scaled to trace $`1-2p`$. It is already invariant under twirling and receiver exchange.

The extension is positive, has trace one, and has the prescribed flag probabilities and Bell weights at both outputs. A twirled marginal in either flag is isotropic, so its trace and Bell weight fix it uniquely. This gives the full quantum marginals $`J_0,J_1`$, including the correlations with the reference.

To obtain the displayed criterion, substitute $`a/p=t/(t+K)`$, $`b/p=u/(t+K)`$ into the last inequality, take nonnegative square roots, and isolate the remaining radical:

```math
\sqrt t-\sqrt{u/D}
\le \sqrt{\frac KD(t+K-u)}.
```

Here $`t\ge Du`$ because $`v>v_\infty`$, so squaring is valid and gives $`(\sqrt t-\sqrt{Du})^2\le K^2`$. As $`\sqrt t\ge\sqrt{Du}`$, this is exactly the finite-order theorem.

## Visibility and paid order counts

For $`N>K^2`$, there is a unique critical visibility $`v_{\mathrm{crit}}(N,d)`$ in $`(v_\infty,1)`$. Antidegradability holds up to and including that value. Solving at equality gives

```math
v_{\mathrm{crit}}(N,d)=1-\frac{1}{N-1}
 \left(\frac{\sqrt{(D+1)N-K^2}-K\sqrt D}{D+1}\right)^2.
```

At fixed dimension,

```math
v_{\mathrm{crit}}(N,d)=\frac{D}{D+1}
  +\frac{2K\sqrt D}{(D+1)^{3/2}}N^{-1/2}
  +O_d(N^{-1}).
```

The finite-size visibility excess decays as the inverse square root of the number of orders. Equivalently, the first order count that escapes antidegradability diverges quadratically as visibility decreases to $`v_\infty`$ from above. To compute this count for any $`v>v_\infty`$, let $`\delta_v=(D+1)v-D`$ and solve the quadratic in $`\sqrt{N-1}`$. The first integer outside the region is

```math
N_{\min}(v,d)=2+\left\lfloor
 \left(\frac{K\sqrt{D(1-v)}+\sqrt{K^2v-\delta_v}}{\delta_v}\right)^2
 \right\rfloor.
```

This counts physical uses of the depolarizing slots per effective invocation. For qubit targets, visibility $`0.90`$ requires at least 88 slots and visibility $`0.81`$ requires at least 11,263 slots to escape antidegradability. At $`0.80`$ no finite count does. The [verification instructions](../verification/README.md) give finite checks of both flags, the visible thresholds, and the extension construction.

## Prior geometry and scope

The cyclic channel and its output flags come from [Chiribella, Wilson, and Chau, Eqs. (7)–(9) and Appendices D–F](https://arxiv.org/abs/2005.00618). The cross-sector Bell geometry is part of the established isotropic joinability region in [Johnson and Viola, Corollary III.4](https://arxiv.org/abs/1305.1342). The calculation here solves the flag allocation for the specified finite-order noisy channel, which includes a second branch with a nonzero Bell weight. Its resource consequence concerns the complete channel and the physical dephasing specified above. Other patterns of controller noise or an accessible noise record require their own analysis.
