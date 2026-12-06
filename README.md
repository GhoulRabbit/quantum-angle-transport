# The metricity threshold for quantum transport with the Fubini-Study cost

Zirun Nie · Qiuzhen College, Tsinghua University · 6 December 2026 · Version 1.1

[Read the paper](paper.pdf) · [TeX source](paper.tex) · [Verification script](verify.py) · [Paper page](https://ghoulrabbit.github.io/quantum-angle-transport/)

## Does one-step quantum Wasserstein transport with the Fubini–Study ground distance satisfy the triangle inequality?

Exactly for 2 ≤ p ≤ ∞, in every complex separable Hilbert space of dimension at least two. It then equals the Bures angle. With the pure-state Bures chord cost it equals the Bures distance for the same orders. For every 1 ≤ p < 2 three commuting qubit states violate both triangle inequalities.

Tóth and Pitrik proved the maximal mean-overlap identity and the order-two Bures chord formula in Theorems 1 and 2. Here a second condition makes every overlap equal, giving the full angle and chord thresholds. Miller treated the Hilbert–Schmidt cost at order two. [Beatty and Stilck França](https://arxiv.org/abs/2402.16477) · [Borsoni, Remark 3.9](https://arxiv.org/abs/2512.01722) · [Miller, §7](https://arxiv.org/abs/2609.03769) · [Tóth and Pitrik, Theorems 1–2](https://arxiv.org/abs/2506.14523v6) · [First public version](https://github.com/GhoulRabbit/quantum-angle-transport/tree/af933b6d02f090be895b4a1786cc14cff1531859)

## 以纯态夹角为成本的量子 Wasserstein 距离，在哪些阶数满足三角不等式？

分界恰为二阶。二阶及以上等于 Bures 角，一阶到二阶之间（含一阶）有可交换的量子比特反例。Tóth 和 Pitrik 先前已证明弦长成本的二阶公式。本文给出两种成本的完整阶数分界，以及一般径向成本在固定保真度下的尖锐上下界。

## Verification

The NumPy script constructed plans for 35 matrix pairs in dimensions 2–8, including singular matrices. The largest absolute reconstruction or diagonal residual was 2.64e-15. It also checked both qubit witnesses at six subquadratic orders. The bounds and limiting arguments are proved in the paper. No Lean formalization or external peer review is claimed for this version.

PDF SHA-256 `3bc872bf30dcba8f6c39cba3c263209894c0252303dffdfcae4d334dd526a0a5`.

## Citation

Zirun Nie. The metricity threshold for quantum transport with the Fubini-Study cost. Preprint, version 1.1, 6 December 2026. https://ghoulrabbit.github.io/quantum-angle-transport/
