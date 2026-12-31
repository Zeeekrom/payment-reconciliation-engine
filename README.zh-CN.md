# Payment Reconciliation Engine

[English](README.md) · **简体中文**

三个模拟支付渠道的对账：每笔付款是什么状态，只由固定的代码决定；AI 只读、只解释、只起草。**原型**：不处理真实付款。

| | |
|---|---|
| **问题** | 通过多家支付服务商收款的企业，要根据自己管不了的报告来确认每一笔付款：格式各不相同，通知会重复发，渠道之间会互相矛盾，有的干脆不出声。对错了，没付钱的订单就会被标成已付。让 AI 帮忙，还得有东西拦住它，不让它改付款状态。 |
| **我做了什么** | 一个跑在三个模拟渠道上的对账引擎：每条报告原样存进只能追加的日志，固定规则把每笔付款标成已确认、失败、待定或「待复核」，复核只有人能定。上面加了两样：一个只读的助手，回答「这笔付款怎么了」；一支 AI 开发小队，它写的代码要先过一道由代码执行的检查。 |
| **关键取舍** | 核心里不用任何 AI 模型，互相矛盾或认不出的信号交给人，不靠猜。AI 写的代码能不能进来，看的是代码自己重新跑一遍测试的结果，不看 AI 审查员批不批：有一次它讲出一番道理，批准了测试没全过的草稿。 |
| **结果** | 同一个问题「这笔付款为什么卡住了」，用同一套循环和只读工具问三家厂商的模型，3 个都答对（2026 年 11 月 20 日）。放行检查真的拦过：一份测试没全过的草稿，AI 审查员批准了，我为了试它也点了批准，它照样没放行。独立测试一轮（[T3](https://github.com/Zeeekrom/ai-verification-evaluation-showcase/blob/main/README.zh-CN.md)）查出 2 个缺陷，在完整项目里都已修好；为检验测试故意埋的 107 个小 bug，现在全部抓得到。 |
| **我做的，AI 做的** | 渠道适配器和判定规则由我手写；其余代码，包括把它们接起来的部分、人工复核那一步和助手，由 AI 写（Claude Code、Codex 和上面那支 AI 小队）。规格、规则、怎么检查，以及每次接受或拒绝，由我定。 |
| **出过的问题和局限** | AI 写的代码通过了 AI 自己写的测试、检查和我的审查，结果还是把本地时间当成 UTC 记了下来；两天后接上接口、真的调用一次才暴露，已修好。影片讲的就是这件事。局限：渠道是模拟的，不能用于生产；T3 查出的 2 个缺陷，这份公开快照只修好了 1 个。 |
| **用了什么** | Python（FastAPI）· GLM、Claude、GPT 的 API · Azure · Cloudflare · GitHub Actions |

<a href="docs/poster.zh.jpg"><img src="docs/poster.zh.jpg" width="300" alt="一页海报"></a>

**一页海报** · [English](docs/poster.en.jpg)

> [!IMPORTANT]
> **想看完整的项目材料？** 设计说明、结构图、数据和关键代码都在里面。如果你有我的简历，点简历里的“Project notes”就能直接查看；也可以留个邮箱，我给你开通。
>
> [![找我要项目材料](https://img.shields.io/badge/%E6%89%BE%E6%88%91%E8%A6%81%E9%A1%B9%E7%9B%AE%E6%9D%90%E6%96%99-f0b44c?style=for-the-badge)](https://invite.evanh.dev/zh/request/) [![已经开通？登录 →](https://img.shields.io/badge/%E5%B7%B2%E7%BB%8F%E5%BC%80%E9%80%9A%EF%BC%9F%E7%99%BB%E5%BD%95%20%E2%86%92-2d5aa0?style=for-the-badge)](https://invite.evanh.dev/zh/p9/)

<table>
<tr>
<td align="center" width="50%"><a href="https://zeeekrom.github.io/payment-reconciliation-engine/film/"><img src="film/preview.jpg" alt="Passed Everything，本项目的讲解式工程调查片"></a><br><b>影片</b> · 3:57</td>
<td align="center" width="50%"><a href="https://agent.evanh.dev/zh/walkthrough/"><img src="docs/walkthrough.zh.jpg" alt="一次真实运行，逐行讲解：助手的一次运行和每一步跑的代码"></a><br><b>讲解动画</b> · 1:29</td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://agent.evanh.dev/zh/"><img src="docs/explorer-replay.zh.jpg" alt="Agent Run Explorer 回放版：助手工具调用循环的录制运行，人人可看"></a><br><b>回放</b></td>
<td align="center" width="50%"><a href="https://agent-live.evanh.dev/live/zh/"><img src="docs/explorer-live.zh.jpg" alt="Agent Run Explorer 实时版：问你自己的问题，仅限受邀"></a><br><b>实时</b> · 仅限受邀</td>
</tr>
</table>

**能看到什么**

- **只有代码能定支付状态。** 核心层不调用模型。同一笔付款既有成功又有失败，就交给人判断，不去猜。→ [讲解动画](https://agent.evanh.dev/zh/walkthrough/) · [状态机](app/core/state_machine.py)
- **模型只点名工具，代码来跑。** 逐步看录下来的运行：每一步处理的数据，和当时跑到的代码。→ [回放](https://agent.evanh.dev/zh/) · [循环代码](app/copilot/copilot.py)
- **真的调模型。** 实时版可以自己提问，GLM、Claude 或 GPT 跑同一套循环和同样的只读工具。→ [实时版（仅限受邀）](https://agent-live.evanh.dev/live/zh/)
- **AI 起草的代码要过代码层面的检查。** 测试再跑一遍，全部通过才能写进源码；AI 审查员的批准不算数。→ [影片](https://zeeekrom.github.io/payment-reconciliation-engine/film/)
- **一个 AI 智能体每周来看一次这个仓库，由人来合并。** 有合适的小事，它就开一个草稿 PR；没有，就写一份报告说明原因。每个 PR 都自动跑测试。→ [智能体日志](agent/LOG.md) · [测试记录](https://github.com/Zeeekrom/payment-reconciliation-engine/actions/workflows/tests.yml)

这里是展示用的快照，完整项目不公开。→ [状态、源码和条款](#状态源码和条款)

## 给谁用

| 角色 | 这个项目给他们看什么 |
|---|---|
| 客服或运营 | 一笔付款发生了什么、为什么是这个状态：助手查记录、注明出处，证据不够就直说 |
| 支付工程师 | 接一个新渠道只是多写一个适配器，规则不用动 |
| 审核或审计 | 每个渠道原话说了什么，和据此得出的结论分开保存 |

这些角色说的是设计面向谁，不是真实用户。

## 一笔付款从头到尾

1. **渠道发来报告。** 三个模拟渠道，各有各的格式：一个发整句话，一个发状态码，一个有时什么都不发。
2. **报告按原样留存。** 写进只追加的日志；重复送达的通知只存一次。
3. **这笔付款的所有报告重读一遍**，翻译成统一的结果。没人认得的状态记为“未知”，不算失败。
4. **固定规则来定。** 成功和失败同时出现，或者有任何“未知”，就转人工复核。
5. **人来了结复核。** 有争议的付款只有人能定为成功或失败，记录里保留它依据的那些报告。
6. **客服可以问为什么。** 助手用只读工具查这笔付款，解释它为什么是这个状态，并注明出处。它改不了状态。

## 怎么保证靠谱

- **证据和结论分开。** 原始报告从不修改；当前状态由它们推出来，随时可以重算。
- **助手不知道就说不知道。** 只根据工具查到的内容回答；查不到相关内容，就说证据不足。
- **模型能换，规矩不变。** 同一套循环和只读工具可以跑在 GLM、Claude 或 GPT 上。
- **安全边界。** 实时版只放受邀的人；模型密钥只放在服务器上，不进仓库，也不发给浏览器。

## 现在能做什么、不能做什么

- **能做：** 三个渠道适配器、规则和人工复核；只读助手接真实模型，有回放版和仅限受邀的实时版；每个 PR 都自动跑测试。
- **没做：** 退款（一律转人工复核）；分辨真的重复扣款和重复送达的通知；自动检查助手的回答。
- **不能用于生产：** 没有登录和用户角色。

## 想看更多？

完整源码、架构和设计说明、完整的测试和提示词不在这里公开，可约看：[领英私信我](https://www.linkedin.com/in/evan-h-165976301/)，或发邮件到 [yuxianghuang2026@gmail.com](mailto:yuxianghuang2026@gmail.com)。

## 状态、源码和条款

这是一个个人工程项目，不是支付服务。本仓库是精选快照：核心层、助手的循环和工具、核心层的一部分测试、助手提示词的公开摘要、一部影片和上面的图。其余部分不公开。

© 2026 Payment Reconciliation Engine，保留所有权利，见 [LICENSE](LICENSE)。未经书面许可，不得复制、转载或改编本仓库的任何内容，也不得用手工、自动化工具或 AI 克隆工具重建项目的代码和设计；除法律允许的情形外，不得对代码进行逆向工程；不得抓取、批量下载这些内容，或把它们用于训练、评测 AI 模型。法律本身允许的使用（如为评论、新闻报道合理引用）不受影响。欢迎分享链接。`requirements.txt` 里的 Python 包不在本仓库中，各自保留自己的许可。影片用到的第三方字体、音乐和语音列在它的[条款页](https://zeeekrom.github.io/payment-reconciliation-engine/film/terms.html)（英文）；Agent Run Explorer 和讲解动画用到的第三方部分（语音、字体、代码着色）列在它们的[条款页](https://agent.evanh.dev/zh/terms.html)。如需许可，请通过 [LinkedIn](https://www.linkedin.com/in/evan-h-165976301/) 或邮件 [yuxianghuang2026@gmail.com](mailto:yuxianghuang2026@gmail.com) 联系我。
