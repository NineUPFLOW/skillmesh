---
name: ppt-keynote
description: "An operating-model redesign for a scaling logistics firm — the diagnosis, the target model, and the transition roadmap. Built as a decision-grade consulting deck for client sponsor, ops leaders."
license: Apache-2.0
triggers:
  - consulting-final-deck
  - consulting
  - Present an Operating-Model Redesign like a Strategy Engagement Lead
  - "像战略项目负责人一样讲运营模式重设计"
  - consulting-deliverable
  - strategy
  - client
  - html deck
  - html slides
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/examples/ppt-keynote/SKILL.md
  source_commit: a23b2a34d55db8ffc1159d877993c630c1f55f5f
  source_url: "https://github.com/nexu-io/open-design/tree/a23b2a34d55db8ffc1159d877993c630c1f55f5f/plugins/_official/examples/ppt-keynote"
  upstream_name: ppt-keynote
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-16T01:17:31Z"
  upstream_category: slides
  upstream_tags: consulting, consulting-final-deck, strategy, consulting-deliverable, client, decision-deck, commercial-slide-agent, ppt-keynote
---

【模板: Keynote 风格 PPT】
- 每张幻灯片是一个 `<section class="slide">`, 整体宽 1280 高 720, 居中显示, 背景渐变。
- 单页内容极简: 大标题 + 1-3 行支持文字; 或一张数据图; 或一个金句。
- 字号: 标题 `text-7xl font-semibold tracking-tight`, 副标题 `text-2xl text-neutral-500`。
- 第一页是封面 (主题 + 演讲者 / 日期), 最后一页是 "Thanks." 或行动号召。
- 顶部右上角小指示器: 当前页 / 总页数。
- 加一段 JavaScript 监听 ArrowLeft / ArrowRight / 空格键切换 slide; 同时维护 hash (#/3)。
- 每页之间用 fade-in 动画。
- 保持留白, 数据卡片用 grid 布局对齐, 颜色克制。
