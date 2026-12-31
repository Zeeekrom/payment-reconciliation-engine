# Payment Reconciliation Engine

**English** · [简体中文](README.zh-CN.md)

Payment reconciliation for three simulated channels: fixed code alone decides each payment's status; AI only reads, explains and drafts. **Prototype**: no real payments.

| | |
|---|---|
| **Problem** | A business that takes payments through several providers has to settle each payment from reports it does not control: different formats, repeated notices, channels that disagree or go silent. Matched wrongly, an order is marked paid when it was not. And if AI helps, something has to stop it from changing a payment's status. |
| **What I built** | A reconciliation engine for three simulated channels: an append-only log of every report as it arrived, and fixed rules that mark each payment confirmed, failed, pending or "needs review", where only a person can settle a review. On top: a read-only assistant that answers "what happened to this payment?", and an AI development team whose code must first pass a check run in code. |
| **Key choice** | No AI model in the core; conflicting or unknown signals go to a person instead of a guess. Whether AI-written code gets in depends on the tests, re-run by code, not on the AI reviewer's approval: it once argued its way to approving a draft whose tests had not all passed. |
| **Results** | The same "why is this payment stuck?" question, asked through the same loop and read-only tools to three vendors' models: 3 of 3 answered correctly (20 November 2026). The check has stopped a real draft: its tests had not all passed, the AI reviewer approved it, I approved it too to try the check, and it still did not get in. An independent test round ([T3](https://github.com/Zeeekrom/ai-verification-evaluation-showcase)) found 2 defects, both fixed in the full project; the tests there now catch all 107 small bugs planted to test them. |
| **My part, AI's part** | I wrote the channel adapters and the decision rules by hand. AI wrote the rest (Claude Code, Codex and the AI team above), including the code that joins them up, the review step and the assistant. I set the spec and the rules, decided how each result is checked, and accepted or rejected every change. |
| **What went wrong, and limits** | AI-written code passed its own AI-written tests, the check and my review, and still logged local time instead of UTC; the first real call through an endpoint, two days later, exposed it, and it was fixed. The film is about it. Limits: the channels are simulated and it is not for production; this public snapshot has the fix for only 1 of the 2 defects T3 found. |
| **Tools** | Python (FastAPI) · GLM, Claude and GPT APIs · Azure · Cloudflare · GitHub Actions |

<a href="docs/poster.en.jpg"><img src="docs/poster.en.jpg" width="300" alt="One-page poster"></a>

**One-page poster** · [中文](docs/poster.zh.jpg)

> [!IMPORTANT]
> **Want the full project materials?** Design notes, diagrams, data and selected code. If you have my résumé, click “Project notes” in it to read them; or leave your email and I'll open them for you.
>
> [![Ask for the materials](https://img.shields.io/badge/Ask%20for%20the%20materials-f0b44c?style=for-the-badge)](https://invite.evanh.dev/request/) [![Already have access? Sign in →](https://img.shields.io/badge/Already%20have%20access%3F%20Sign%20in%20%E2%86%92-2d5aa0?style=for-the-badge)](https://invite.evanh.dev/p9/)

<table>
<tr>
<td align="center" width="50%"><a href="https://zeeekrom.github.io/payment-reconciliation-engine/film/"><img src="film/preview.jpg" alt="Passed Everything, a narrated engineering investigation of this project"></a><br><b>Film</b> · 3:57</td>
<td align="center" width="50%"><a href="https://agent.evanh.dev/walkthrough/"><img src="docs/walkthrough.jpg" alt="One real run, line by line: a narrated walkthrough of one assistant run and the code that ran"></a><br><b>Walkthrough</b> · 1:29</td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://agent.evanh.dev/"><img src="docs/explorer-replay.jpg" alt="Agent Run Explorer replay: recorded runs of the assistant's tool-calling loop, open to all"></a><br><b>Replay</b></td>
<td align="center" width="50%"><a href="https://agent-live.evanh.dev/"><img src="docs/explorer-live.jpg" alt="Agent Run Explorer live mode: ask your own question, invite only"></a><br><b>Live</b> · invite only</td>
</tr>
</table>

**What you can check**

- **Only code sets a payment's status.** The core calls no model. When one payment gets both a success and a failure, it goes to a person instead of a guess. → [walkthrough](https://agent.evanh.dev/walkthrough/) · [state machine](app/core/state_machine.py)
- **The model names tools; the code runs them.** Step through recorded runs, with the data each step handled and the code that ran. → [replay](https://agent.evanh.dev/) · [the loop](app/copilot/copilot.py)
- **It runs on real models.** Ask your own question; GLM, Claude or GPT drive the same loop and the same read-only tools. → [live, invite only](https://agent-live.evanh.dev/)
- **AI-drafted code must pass a check in code.** The tests are run again, and only a clean pass lets the code in; the AI reviewer's approval does not count. → [film](https://zeeekrom.github.io/payment-reconciliation-engine/film/)
- **An AI agent looks at this repository once a week; a person merges.** If there is a suitable small task it opens a draft pull request; if not, it writes a report saying why. The tests run on every pull request. → [agent log](agent/LOG.md) · [test runs](https://github.com/Zeeekrom/payment-reconciliation-engine/actions/workflows/tests.yml)

This is a showcase snapshot; the full project is private. → [Status, source and terms](#status-source-and-terms)

## Who it is for

| Role | What the project shows them |
|---|---|
| Support or operations staff | What happened to a payment and why, from an assistant that looks up the record, cites its sources and says when the evidence is not enough |
| Payments engineer | A new provider is one more adapter, not a change to the rules |
| Reviewer or auditor | What each channel actually said, kept apart from the conclusion drawn from it |

These roles describe who the design is for, not real users.

## One payment, start to finish

1. **A channel reports.** Three simulated channels, each in its own format: one sends full sentences, one sends codes, one sometimes sends nothing.
2. **The report is kept as it arrived.** It goes into an append-only log; a re-delivered notification is stored once.
3. **Every report for the payment is read again** and translated into shared outcomes. A status nobody recognises becomes "unknown", not a failure.
4. **Fixed rules decide.** Success and failure together, or anything unknown, go to review.
5. **A person settles a review.** Only a person can mark a disputed payment as succeeded or failed, and the record keeps the reports it was based on.
6. **Support can ask why.** The assistant looks the payment up with read-only tools and explains its state, with sources. It cannot change it.

## How it is kept honest

- **Evidence and conclusion are kept apart.** The raw reports are never edited; the current status is derived from them and can be recomputed.
- **The assistant says when it doesn't know.** It answers only from what its tools returned, and when nothing relevant is found it says the evidence is insufficient.
- **The model can be swapped; the rules stay.** The same loop and the same read-only tools run on GLM, Claude or GPT.
- **Security boundaries.** Live mode admits only invited people, and model keys stay on the server, never in this repository or the browser.

## What it can and can't do today

- **Working:** three channel adapters, the rules and the review step; the read-only assistant on real models, with a replay and an invite-only live demo; automated tests on every pull request.
- **Not built:** refunds (they go to review); telling a genuine double charge from a re-delivered notification; an automatic check on the assistant's answers.
- **Not production:** no authentication or user roles.

## Want the details?

The full source, the architecture and design notes, the full test suite and the prompts are not published here. They are available on request: [message me on LinkedIn](https://www.linkedin.com/in/evan-h-165976301/) or email [yuxianghuang2026@gmail.com](mailto:yuxianghuang2026@gmail.com).

## Status, source and terms

A personal engineering project, not a payment service. This repository is a curated snapshot: the core, the assistant's loop and tools, part of the core's tests, a public outline of the assistant prompt, a film and the images above. The rest is private.

© 2026 Payment Reconciliation Engine. All rights reserved; see [LICENSE](LICENSE). Without written permission, nothing in this repository may be copied, republished or adapted, and the project's code and design may not be rebuilt, whether by hand, with automated tools or with AI cloning tools. The code may not be reverse engineered except where the law allows, and the content may not be scraped, bulk-downloaded or used to train or evaluate AI models. Uses the law already allows, such as fair dealing for review or news reporting, are not affected. Sharing links is welcome. The Python packages in `requirements.txt` are not included and keep their own licences. The film's third-party fonts, music and voice are listed on its [terms page](https://zeeekrom.github.io/payment-reconciliation-engine/film/terms.html); the Agent Run Explorer and the walkthrough list theirs (voice, fonts, code highlighting) on [their terms page](https://agent.evanh.dev/terms.html). To ask for permission, contact me on [LinkedIn](https://www.linkedin.com/in/evan-h-165976301/) or by email at [yuxianghuang2026@gmail.com](mailto:yuxianghuang2026@gmail.com).
