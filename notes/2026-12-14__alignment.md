**Email:** bojue.math@gmail.com\
**Version:** 1.0.0\
**Last Updated:** 2026-12-14 12:10:30

# Monday · Alignment in Practice

## Concept

预习: AI alignment 关注系统行为是否符合人的意图. Reinforcement learning 以累积奖励评价策略. Goal misgeneralisation 指环境改变后系统仍有能力行动, 却追求非预期目标.

## Mathematics

训练集只含互素正整数对, 此时返回常数 1 与计算最大公约数的得分相同. 在输入 $(12,18)$ 上两者分别返回 1 和 6. 这说明训练数据不足以区分规则, 不能单凭一次错误断言模型的目标.

课堂问题: 怎样设计一个对照任务, 排除模型不会求最大公约数的解释?

## Evidence

自主练习: 写一段证明, 说明对正整数 $a,b,d$ 和整数 $u,v$, 以下检查通过时 $d$ 必为最大公约数. 在证明中给出删去最后一个条件会误收的例子.

$$
d\mid a,\qquad d\mid b,\qquad au+bv=d.
$$

起点: $12(-1)+18(1)=6$. 试追踪任一公因数与右端的关系.

## Research Question

验证器检查了输出的正确性, 它能否据此判断求解者的目标?
