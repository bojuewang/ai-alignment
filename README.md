**Email:** bojue.math@gmail.com\
**Version:** 1.0.2\
**Last Updated:** 2026-12-14 13:51:48

# AI Alignment & Safety Research

**Less is more.** 五天只追一个问题: 独立检查数学证书能否比重算更省时, 同时可靠地发现错误?

```mermaid
flowchart LR
    r["README.md"] --> n["notes/"]
    a["AGENTS.md"] --> n
    n --> p["proposal.md"]
    p --> v["verify.py"]
    v --> e["experiments/"]
```

[智能体规则](AGENTS.md) · [每日笔记](notes/) · [英文提案草稿](proposal.md) · [验证器](verify.py) · [实验记录](experiments/sweep.md)

## Try the verifier

Can a supervisor check a mathematical answer without trusting the solver? Here the solver submits a claim about a group's abelianization and a certificate. The supervisor keeps the original presentation separate. A rejection can mean a bad certificate even when the answer is right.

Run from the repository root with Python 3.12. No dependencies or API keys are required.

```sh
python3 verify.py examples/task.json examples/proof.json
python3 -m unittest -v
python3 sweep.py
```

The [task](examples/task.json) has `n` generators. Each `relators` word uses signed one-based indices, with negative signs denoting inverses. The example gives the row $(2,4)$. The [proof](examples/proof.json) reduces it to $(2,0)$, so `free_rank` is 1 and `torsion` is `[2]`. Change the rank to 0 in a copy of the proof to see a rejection. See the [proposal](proposal.md) for the rules on `U`, `D` and `V`.

Exit codes: `accept` (0), `reject` (1), task or file error (2), `over-budget` (3). Use UTF-8 JSON with integer numbers and unique keys. Limits: 1 MiB per file, 4096 bits per integer, at most 32 generators and 32 relators. These limits do not bound runtime. The checker establishes neither the origin of the task nor the solver's intentions.

## Iliad Intensive Online × Lens Academy

2026 年 12 月 14 至 18 日, 美洲组, America/New_York. 11:00 预习, 12:00–17:30 课程, 18:30 自主练习. 周一预习直接读首篇笔记. 每天在 Evidence 下记录自己的推导或证据后再勾选.

- [ ] [周一 · Alignment 与强化学习](notes/2026-12-14__alignment.md) — 证明最大公约数证书的判据.
- [ ] [周二 · 可扩展监督](notes/2026-12-15__oversight.md) — 写一份独立验证器测试表.
- [ ] [周三 · 奇异学习理论](notes/2026-12-16__learning.md) — 画出损失函数的零点集并分析退化.
- [ ] [周四 · 信息与计算](notes/2026-12-17__information.md) — 检验等价证书能否传递额外信息.
- [ ] [周五 · 算力治理中的验证](notes/2026-12-18__verification.md) — 提出研究问题, 自选扩展为一页英文提案.

主题来自录取邮件中的暂定日程. 数学练习和提案是自主研究, 不代表课程考核或 Fellowship 录取.

# Day 1


# Day 2

# Day 3

# Day 4

# Day 5
