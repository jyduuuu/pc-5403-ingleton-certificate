# A conditional copy extension for PC-5403

**Jiayi Du** · Stiftung Louisenlund · [0000-0001-8625-5124](https://orcid.org/0000-0001-8625-5124)

Let $A,B,C,D$ be jointly distributed random variables on arbitrary finite alphabets, with Shannon entropy in any fixed logarithmic base greater than one. Write

$$\mathrm{Ing}= I(A;B\mid C)+I(A;B\mid D)+I(C;D)-I(A;B).$$

**Theorem.** $3928\,\mathrm{Ing}+599\,H(ABCD)\ge 0$. Consequently the supremum of $-\mathrm{Ing}/H(ABCD)$ over laws of positive joint entropy is at most $599/3928$. This improves $61/400$ by $1/196400$ since $61\cdot3928-599\cdot400=8$. No matching construction is claimed.

## Construction

For a source tuple $P$ and conditioning tuple $K$ within the old variables $O$, extend the probability mass function by multiplying it by $\Pr(P=f\mid K)$ for each value $f$ of the fresh tuple $F$. Choose any conditional distribution on null events. Summing over $f$ preserves the old law. Given $K$, the fresh tuple is independent of the old variables and has the source's conditional distribution. Two consequences used below are

$$I(F;O\setminus K\mid K)=0,$$

$$H(P_J F_L Q)=H(F_J P_L Q)\quad(Q\subseteq K).$$

Here $J,L$ are arbitrary sets of positions in the source tuple. The second identity holds because the joint conditional law of $P,F$ is a product of two identical factors. This exchanges the entire tuples, including when their individual components are dependent.

Use the following steps in order. The first eight are the construction of [Bo Chen](https://github.com/bochencs/pc5403-ingleton-bound/tree/f99ee0ebcf5cf08c8458b68f1a366ebb077c1149). The ninth takes a new draw of T given the previous conditioning tuple together with L. It uses the actual conditional law in the extended distribution.

| Index | Source | Condition | Fresh | Condition mask |
|---:|---|---|---|---:|
|0|BD|AC|RS|5|
|1|CD|ABS|TU|35|
|2|B|ACRST|V|117|
|3|B|CRSTV|W|372|
|4|A|BCTVW|X|838|
|5|A|BCTVWX|Y|1862|
|6|C|ABTUVWXY|Z|4035|
|7|T|ABCDVWXYZ|L|7951|
|8|T|ABCDVWXYZL|M′|16143|

The last variable is called `M` in `sets.py`. The prime distinguishes it from the supremum. **Correction to the first version.** Given $K=ABCDVWXYZ$, the three variables $T,L,M'$ are conditionally independent and identically distributed. Step 7 gives $T\perp L\mid K$, so the kernel in step 8 satisfies $\Pr(T=m\mid K,L)=\Pr(T=m\mid K)$ almost surely. Step 8 therefore supplies the third factor of the conditional product. The certificate uses only the two stepwise identities above and is unchanged.

### Which permutations preserve the law?

Suppose a source $P$ in a tuple $O$ is repeatedly copied with conditioning sets $K,F_1,\ldots,F_{i-1}$, where $K$ is fixed within $O$. After $r$ draws the mass function is

$$p(o,f_1,\ldots,f_r)=p(o)\prod_{i=1}^r p_{P\mid K}(f_i\mid k(o)).$$

The empty product is the base case. At each step the previous product makes the earlier draws independent of $P$ given $K$. The next kernel therefore equals the same factor on the support, proving the formula by induction. It gives conditional iid sampling including the source given $K$, and exchangeability of the fresh draws even with the whole old tuple retained. Swapping the source with a draw in the full joint law can fail. For example, take constant $K$ and an old variable $R=P$ with $P$ a fair bit. Then $R=P$ surely but $R=F_1$ only half the time.

A later step preserves a permutation of old variables if the old law is invariant, the permutation fixes the later source pointwise and it preserves the later conditioning set as a set. Indeed, both the joint and marginal probabilities in the conditional kernel are invariant under that permutation of the conditioning coordinates on the support. Here $X,Y$ are two fresh draws from $A$ given $BCTVW$. Their transposition survives the $Z,L,M'$ steps because each later condition contains both and each source is fixed. The $L,M'$ transposition follows directly from the product. These disjoint swaps generate the full product of the two fresh permutation groups. Thus the equalities within these families hold for the constructed law. The underlying LP with only selected Shannon and stepwise identities can have additional feasible vectors, so its optimum need not be preserved by adding those equalities. The four relabelings of the originals below are justified separately.

## Integer identity

The finite coefficient list in [submission/certificate.json](submission/certificate.json) is part of this proof. Each of four blocks starts afresh from the original distribution. Positions in ABCDRSTUVWXYZLM′ start at zero and bit $i$ contributes $2^i$. For each term multiply the following expression by its second entry. The symbol $H(\varnothing)$ is zero.

| Term after removal of multiplier | Expression | Count across blocks |
|---|---|---:|
| `entropy, S, K` | $H(SK)-H(K)$ | 16 |
| `mutual, S, T, K` | $H(SK)+H(TK)-H(K)-H(STK)$ | 2932 |
| `independence, i` | First zero identity at step $i$ | 36 |
| `exchange, i, J, L, Q` | Left entropy minus right entropy in the second identity at step $i$ | 800 |

In the exchange terms the two positional masks select components in their listed order. The first two types have positive multipliers and evaluate to nonnegative quantities by discrete Shannon inequalities. The remaining terms vanish with either sign. The sum is thus nonnegative. The two verification procedures detailed in the README check the integer identity below.

All auxiliary coefficients vanish within each block. In order of original masks 1 to 15 the first residual is

```text
-20879100 -15745572 18312336 -2792538 26464176 21330648 -29482488
2792538 17123748 8330772 -7142184 -18312336 -4991843 4991843 2792538
```

The other three residuals permute C with D, A with B, or both. For example the sum on AC is $26464176+21330648+17123748+8330772=73249344$. Adding all four vectors gives $73249344$ times the entropy coefficients of Ing, plus $11170152$ on ABCD. Division by $18648$ gives the theorem. The four relabelings apply to any input law because each term in the symmetrized sum is proved separately.

## Sources and scope

- [OpenRSI-Physics, Physics Commons, PC-5403](https://openrsi.foundation/openrsi-physics/#commons/p/PC-5403), problem statement and comparison values in the [public catalogue](https://openrsi.foundation/openrsi-physics/data/commons_founding.json).
- [Dougherty, Freiling and Zeger, arXiv:1104.3602](https://arxiv.org/abs/1104.3602), abstract for the auxiliary-variable method. [Chang, arXiv:2610.05168](https://arxiv.org/abs/2610.05168), abstract for the four-step $19/124$ bound. The program was read in the community materials. The published proof was not independently audited here.
- [Claudio Mattioni, #500](https://github.com/OpenRSI-Foundation/physics-commons/issues/500), six-step $185/1212$ result and two A copies.
- [Bo Chen, #885](https://github.com/OpenRSI-Foundation/physics-commons/issues/885), [proof and search code](https://github.com/bochencs/pc5403-ingleton-bound/tree/f99ee0ebcf5cf08c8458b68f1a366ebb077c1149) for the eight-step baseline. The exchange convention, omitted RS margin and nested copy strategy informed this work. We checked Chen's public certificate by exact expansion. See also the [official check of that baseline](https://github.com/OpenRSI-Foundation/physics-commons/issues/885#issuecomment-7682334264).

- [Peichen Wei, #903](https://github.com/OpenRSI-Foundation/physics-commons/issues/903) subsequently reported the stronger bound $3/20$ using two distinct programs. The [pinned certificate](https://github.com/peichenwei566/pc5403-ingleton-3-20/tree/54650563d22758d0ff2f2640b9f61c7838fda1fd) also passes our local expansion with scale 251760 and entropy coefficient 37764. The present nine-step identity is a partial result.
