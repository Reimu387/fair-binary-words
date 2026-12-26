# Rotations, Factor Complexity and Extremal Factorizations of Fair Binary Words

**Xuanming Zhang** · 26 December 2026 · Preprint, version 1.0

[English paper](fair-words-en.pdf) · [中文论文](fair-words-zh.pdf) · [English LaTeX](fair-words-en.tex) · [中文 LaTeX](fair-words-zh.tex) · [Verification code](verify_fair.py) · [Expected output](verification.txt)

A binary word is *fair* if it has as many scattered occurrences of `01` as of `10`. For instance, the ones in `1000110` have positions summing to 12 from either end. This condition is related to [OEIS A359402](https://oeis.org/A359402) and [A222955](https://oeis.org/A222955).

## Main result

Let $M(n)$ be the maximum, over all length-$n$ binary words, of the minimum number of nonempty fair pieces in a factorization. Theorem 4 gives an exact formula addressing the question in [Richomme, Section 6.3](https://doi.org/10.1016/j.tcs.2025.115732). In particular,

$$M(n+16)=M(n)+5\qquad(n\ge 6).$$

The proof combines a finite search for the upper bound with an explicit infinite family of extremal words. For example, `00101100101011001011` requires eight pieces. The first three theorems concern distinct fair rotations, periodic words with arbitrarily long fair factors, and the fair complexity of the Thue–Morse word.

## 公平二进制词的循环移位、因子复杂度与极值分解

把一个词切成非空公平因子所需的最少段数称为公平长度。本文给出固定长度下最大公平长度的精确公式，并证明从长度 6 起，词长每增加 16，最大公平长度就增加 5。前三个定理可独立手算证明，第四个定理的计算部分见附录和随附程序。

## Reproduction

Use Python 3.9 or later. No external packages or network access are needed.

```sh
python verify_fair.py
python verify_fair.py --examples
```

The first command runs the finite checks required for Theorem 4. The second additionally checks examples for Theorems 1–3. Compare the output of the second command with [verification.txt](verification.txt). The certificate checks 1,687 state occurrences and 154 sign conditions. The manuscript proves why these checks cover arbitrary lengths.

Compile each source twice with XeLaTeX. The Chinese edition uses the Windows font set in `ctexart`. On other systems, select a locally available CTeX font set.

## Status and attribution

This manuscript has not been peer reviewed. Independent verification and references to related work are welcome. Xuanming Zhang selected the starting problem and directed the investigation. OpenAI ChatGPT (Codex) proposed the extensions, developed the proofs, wrote and ran the verification program, searched the literature and drafted the manuscripts.

The manuscripts, typesetting sources and documentation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Python code is released under the [MIT License](LICENSE-MIT).
