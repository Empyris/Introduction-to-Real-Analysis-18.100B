# Bolzano–Weierstrass 性质 ⇒ 开覆盖有有限子覆盖

## 命题

设 $(X,d)$ 是 metric space（度量空间）。若 $X$ 具有 Bolzano–Weierstrass property（博尔扎诺—魏尔斯特拉斯性质）——每个 sequence（序列）都有收敛到 $X$ 中某点的 convergent subsequence（收敛子序列）——则 $X$ 的每个 open cover（开覆盖）都有 finite subcover（有限子覆盖）。

> 归属：TBB 定理 13.94 的 (1)⇒(2)（书页 602–603，取 $K=X$）。原书走 separable（可分的） + Lindelöf 路线；下面用 Lebesgue number（勒贝格数）路线。

**记号**：

```math
B(x,r):=\{y\in X:\ d(x,y)<r\},\qquad
\operatorname{diam}(E):=\sup\{d(y,z):y,z\in E\},\quad \operatorname{diam}(\varnothing):=0.
```

```math
\mathrm{BW}(X)\ :\iff\ \forall (x_n)_{n\ge1}\subset X\ \exists (n_k)_{k\ge1}\ \text{strictly increasing}\ \exists x\in X:\ d(x_{n_k},x)\to0.
```

$\mathbb N_0:=\mathbb N\cup\{0\}$；$m=0$ 时空并集约定为 $\varnothing$；$\{U_\alpha\}_{\alpha\in A}$ 是 open cover（开覆盖）指每个 $U_\alpha$ 是 open set（开集）且 $X=\bigcup_{\alpha\in A}U_\alpha$。

## 引理 1：Bolzano–Weierstrass 性质 ⇒ totally bounded（全有界）

### 讲解

只要 $X$ 有 Bolzano–Weierstrass property（博尔扎诺—魏尔斯特拉斯性质），对任意精度 $\varepsilon$，都能挑有限个点，用有限个半径 $\varepsilon$ 的 open ball（开球）盖住 $X$。球只有有限个，$X$ 本身可以无限。

**证明打算干什么**：要证「有限个 $\varepsilon$-球盖得住」。直接指认一般指不出来，所以反证——固定一个假想的坏 $\varepsilon$：任何有限个半径 $\varepsilon$ 的球都盖不住 $X$。

**为什么能一直造新点**：手里已有 $x_1,\dots,x_{n-1}$，坏 $\varepsilon$ 保证这 $n-1$ 个球盖不住 $X$，所以有 $x_n$ 落在所有旧球之外，于是它离每个旧点都 $\ge\varepsilon$。每添一个点，都和之前所有点拉开 $\varepsilon$。

**为什么这个序列没有收敛子列**：收敛子列的尾部必须挤成一团——充分靠后的任意两项距离小于 $\varepsilon$。可构造保证任意两项距离 $\ge\varepsilon$。所以它抽不出收敛子列，与 Bolzano–Weierstrass property（博尔扎诺—魏尔斯特拉斯性质）冲突；坏 $\varepsilon$ 不存在，每个 $\varepsilon$ 都有有限网。

**别把有界混进来**：bounded（有界）是装进一个球，totally bounded（全有界）是每个精度都能用有限个球盖住。在 $\ell^2$ 空间中，standard basis（标准基）向量 $e_1,e_2,\dots$ 两两距离为 $\sqrt2$：有界，但 $\varepsilon=1/2$ 时每球至多装一个，有限个球盖不住全部。

### 形式陈述

```math
\mathrm{BW}(X)\ \Longrightarrow\ \forall\varepsilon>0\ \exists m\in\mathbb N_0\ \exists x_1,\dots,x_m\in X:\quad X=\bigcup_{i=1}^{m}B(x_i,\varepsilon).
```

### 形式化证明

1. 若 $X=\varnothing$，取 $m=0$，空并集 $=\varnothing=X$。
2. 以下设 $X\ne\varnothing$；反设
   ```math
   \exists\varepsilon_0>0\ \forall m\in\mathbb N_0\ \forall x_1,\dots,x_m\in X\ \exists y\in X:\ \forall i\le m,\ d(y,x_i)\ge\varepsilon_0.
   ```
3. 取 $x_1\in X$。若 $x_1,\dots,x_{n-1}$ 已定义，在 (2) 中取 $m=n-1$ 得 $x_n\in X$ 使 $\forall i<n$，$d(x_n,x_i)\ge\varepsilon_0$。
4. 由 3 归纳得 $(x_n)_{n\ge1}\subset X$，且 $\forall 1\le i<j$，$d(x_i,x_j)\ge\varepsilon_0$。
5. 若存在子列 $x_{n_k}\to x\in X$，则取 $K$ 使 $k\ge K\Rightarrow d(x_{n_k},x)<\varepsilon_0/2$；于是对 $k,l\ge K$，由 triangle inequality（三角不等式）有
   ```math
   d(x_{n_k},x_{n_l})\le d(x_{n_k},x)+d(x,x_{n_l})<\varepsilon_0.
   ```
6. 取 $k<l$ 且 $k,l\ge K$：由 4 得 $d(x_{n_k},x_{n_l})\ge\varepsilon_0$，与 5 矛盾。故 $(x_n)$ 无 convergent subsequence（收敛子序列），与 $\mathrm{BW}(X)$ 矛盾。$\square$

## 引理 2：Lebesgue number（勒贝格数）

### 讲解

给定 $X$ 的一族开集覆盖，总有一个统一尺度 $\delta$：凡是直径小于 $\delta$ 的小块，一定整块待在某一张开集里。

**证明打算干什么**：反证。若不存在这样的 $\delta$，那么每个 $n$ 都有一个反例 $E_n$：直径小于 $1/n$，却横跨到任何一张开集都装不下它。

**关键观察**：$E_n$ 一定非空（空集总在任何开集里，当不了反例）。所以每个 $E_n$ 都能取一点 $x_n$。点列 $(x_n)$ 由 $\mathrm{BW}(X)$ 抽出 $x_{n_k}\to x$。

**$x$ 为什么被装下**：$x$ 落在覆盖中的某张 $U_\alpha$ 里；open set（开集）在 $x$ 周围留出一个球 $B(x,r)\subseteq U_\alpha$。

**$E_{n_k}$ 为什么整块被拖进这个球**：$E_{n_k}$ 直径小于 $1/n_k\to0$，而 $x_{n_k}$ 离 $x$ 很近。$k$ 足够大时 $1/n_k<r/2$、$d(x_{n_k},x)<r/2$。$E_{n_k}$ 任一点 $y$ 到 $x$ 要经 $x_{n_k}$ 绕一下：$d(y,x)\le d(y,x_{n_k})+d(x_{n_k},x)\le\operatorname{diam}(E_{n_k})+r/2<1/n_k+r/2<r$。所以 $E_{n_k}\subseteq B(x,r)\subseteq U_\alpha$，和「$E_{n_k}$ 不被任何开集装下」冲突。

**为什么必须用 triangle inequality（三角不等式）**：我们只有两个小距离（$y$ 到 $x_{n_k}$、$x_{n_k}$ 到 $x$）；要把它们接到「$y$ 到 $x$」上，只能靠这条不等式。

### 形式陈述

$X\ne\varnothing$，$\mathcal U=\{U_\alpha\}_{\alpha\in A}$ 是 $X$ 的 open cover（开覆盖），则
```math
\exists\delta>0\ \forall E\subseteq X:\quad \operatorname{diam}(E)<\delta\ \Longrightarrow\ \exists\alpha\in A,\ E\subseteq U_\alpha.
```

### 形式化证明

1. 反设
   ```math
   \forall n\ge1\ \exists E_n\subseteq X:\quad \operatorname{diam}(E_n)<1/n\ \land\ \forall\alpha\in A,\ E_n\not\subseteq U_\alpha.
   ```
2. 每个 $E_n\ne\varnothing$：若 $E_n=\varnothing$，则 $E_n\subseteq U_\alpha$ 对每个 $\alpha$ 成立，与 1 矛盾。
3. 对每个 $n\ge1$ 取 $x_n\in E_n$；由 $\mathrm{BW}(X)$ 得 $n_1<n_2<\cdots$ 与 $x\in X$ 使 $x_{n_k}\to x$。
4. $x\in X=\bigcup_{\alpha\in A}U_\alpha$，故 $\exists\alpha_0\in A$ 使 $x\in U_{\alpha_0}$；因 $U_{\alpha_0}$ 是 open set（开集），$\exists r>0$ 使 $B(x,r)\subseteq U_{\alpha_0}$。
5. $n_k\ge k$ 给出 $\exists K_1\ \forall k\ge K_1$，$1/n_k<r/2$；$x_{n_k}\to x$ 给出 $\exists K_2\ \forall k\ge K_2$，$d(x_{n_k},x)<r/2$。令 $K=\max(K_1,K_2)$。
6. 对 $k\ge K$ 与任意 $y\in E_{n_k}$，
   ```math
   d(y,x)\le d(y,x_{n_k})+d(x_{n_k},x)\le \operatorname{diam}(E_{n_k})+\frac r2<\frac1{n_k}+\frac r2<r.
   ```
7. 故 $E_{n_k}\subseteq B(x,r)\subseteq U_{\alpha_0}$，与 1 的 $\forall\alpha\in A$，$E_{n_k}\not\subseteq U_\alpha$ 矛盾。$\square$

## 定理

### 讲解

引理 2 先给出尺度 $\delta$；引理 1 对 $\varepsilon=\delta/3$ 给出有限个每个直径 $\le 2\delta/3<\delta$ 的小球盖住 $X$；引理 2 再把每个小球整块塞进一张开集。小球只有有限个，于是只用到有限张开集。

**为什么用 $\delta/3$**：需要小球的直径小于 $\delta$；半径 $r$ 的球直径至多 $2r$，取 $r=\delta/3$ 时 $2\delta/3<\delta$，留出余量、没有等号麻烦。

**逻辑链**：Bolzano–Weierstrass property（博尔扎诺—魏尔斯特拉斯性质） → 全有界 → 覆盖给出尺度 $\delta$ → 有限个 $\delta/3$ 小球 → 每球落进某张 $U_\alpha$ → 有限子覆盖。

### 形式陈述

```math
\mathrm{BW}(X)\ \Longrightarrow\ \text{对每个 open cover（开覆盖）}\ \mathcal U=\{U_\alpha\}_{\alpha\in A},\ \exists F\subseteq A\ (F\ \text{有限}):\ X=\bigcup_{\alpha\in F}U_\alpha.
```

### 形式化证明

1. 若 $X=\varnothing$，取 $F=\varnothing$，则 $F$ 有限且 $\bigcup_{\alpha\in F}U_\alpha=\varnothing=X$。以下设 $X\ne\varnothing$。
2. 由引理 2 得 $\delta>0$ 使 $\forall E\subseteq X$，$\operatorname{diam}(E)<\delta\Rightarrow\exists\alpha\in A$，$E\subseteq U_\alpha$。
3. 由引理 1（取 $\varepsilon=\delta/3$）得有限集 $F_0=\{x_1,\dots,x_m\}\subseteq X$ 使 $X=\bigcup_{i=1}^{m}B(x_i,\delta/3)$。
4. 对每个 $i\le m$，$\operatorname{diam}(B(x_i,\delta/3))\le 2\delta/3<\delta$，故由 2 取 $\alpha_i\in A$ 使 $B(x_i,\delta/3)\subseteq U_{\alpha_i}$。
5. 于是 $X=\bigcup_{i=1}^{m}B(x_i,\delta/3)\subseteq\bigcup_{i=1}^{m}U_{\alpha_i}$；$F:=\{\alpha_1,\dots,\alpha_m\}$ 有限，且 $\bigcup_{\alpha\in F}U_\alpha=X$。$\square$

## 前提承重表

| 前提 | 删掉它 | 崩在哪一步 |
|---|---|---|
| Bolzano–Weierstrass property（博尔扎诺—魏尔斯特拉斯性质） | 无法从序列中抽出收敛子列 | 引理 1 的第 5–6 步；引理 2 的第 3 步 |
| triangle inequality（三角不等式） | 无法把两个小距离接到一起 | 引理 1 第 5 步；引理 2 第 6 步 |
| 每个 $U_\alpha$ 是 open set（开集） | 无法从 $x\in U_\alpha$ 取到 $B(x,r)\subseteq U_\alpha$ | 引理 2 第 4 步 |

全程不依赖 Lindelöf 定理。
