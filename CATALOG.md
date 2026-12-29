# Catalog

530 skills in `library/`, plus 27 installed from their source repo. **67** are in the core set (★), installed by default. The 306 agents are listed [at the end](#agents); 23 of them are installed by default. The core skill `library-router` picks anything else from this catalog when a task needs it.

Install any of them by name or by category, e.g. `./install.sh --add gsap-timeline` or `./install.sh --add motion` (Windows: `.\install.ps1 -Add motion`).

## Design & UI/UX (`design`, 57)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `antislop-ui` | UI and visual skill for antislop. | [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) |  |
| ★ `design-taste-frontend` | - tasteskill v2, the anti-slop frontend skill. | [leonxlnx/taste-skill](https://github.com/leonxlnx/taste-skill) |  |
| ★ `emil-design-eng` | This skill encodes Emil Kowalski's philosophy on UI polish, component design, animation decisions, and the invisible details that make software feel great. | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| ★ `frontend-design` | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. | [anthropics/skills](https://github.com/anthropics/skills) |  |
| ★ `impeccable` | Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashboar | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |  |
| ★ `make-interfaces-feel-better` | Apply concrete design-engineering details that make interfaces feel polished. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `nano-banana-parallax` | Builds scroll-driven 4K multi-plane 2.5D parallax storytelling websites using Gemini image generation and Playwright checks. | [google-gemini/demolab](https://github.com/google-gemini/demolab) | GEMINI_API_KEY or GOOGLE_API_KEY; Node 22+; Playwright |
| `stageshow` | Build faux product UI that looks like a real product, as a still illustration or an animated demo with a cursor. | [benjitaylor/skills](https://github.com/benjitaylor/skills) | Node.js 20.19+; Playwright Chromium to film |
| `ui-research` | Study existing products, components, and docs before designing a UI, then recommend exact implementation details. | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| ★ `ui-ux-pro-max` | UI/UX design intelligence for web, mobile, and desktop. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Python 3 |
| `unslop` | Redesign generic AI-looking pages through ordered passes over spacing, color, type, layout, copy, and motion. By Damir Sokolovsky. | [heydamir/unslop](https://github.com/heydamir/unslop) | Node.js; Playwright for snapshots; ffmpeg for story video |
| ★ `web-design-guidelines` | Review UI code for Web Interface Guidelines compliance. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `algorithmic-art` | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `anatomy` | Build crafted, highly detailed, interactive isometric SVG figures that explain a technical idea as a real physical object (a test rig, a dial gauge, a cabinet of drawers, a plotter | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | Node.js 20.10+ and Chrome |
| `anti-ui-slop` | Stop coding agents from shipping generic UI. | [uizze/uizze](https://github.com/uizze/uizze) | uizze.com account |
| `antislop` | Anti Slop: Rules for AI Coding Agents. | [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) |  |
| `antislop-layoutmobile` | Mobile layout skill for antislop. | [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) |  |
| `apple-design` | Apple's approach to interface design and fluid, physical motion, translated for the web. | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `ask-sonner` | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast() call, promise and loading toasts, updating, dismissing and persisting toasts, sty | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `brand-discovery` | Run a structured, resumable multi-session brand identity interview across 8 modules (purpose, positioning, audience, personality, voice, narrative, founder tension) using laddering | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `brand-guidelines` | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `canvas-design` | Create beautiful visual art in .png and .pdf documents using design philosophy. | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `dashboard-builder` | Build monitoring dashboards that answer real operator questions for Grafana, SigNoz, and similar platforms. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `design-md` | Analyze Stitch projects and synthesize a semantic design system into DESIGN.md files | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + MCP server |
| `design-mobile-apps` | Design mobile app screens with Sleek, edit Sleek projects, and implement their designs in React Native or HTML. | [designed-by-ai/skills](https://github.com/designed-by-ai/skills) | SLEEK_API_KEY (sleek.design) |
| `design-system` | Generate a design system from an existing codebase or audit one for visual consistency: extract tokens (colors, typography, spacing, shadows) into design-tokens.json and CSS custom | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `diagram-design` | Create branded architecture, architecture delta, IT current-state, flowchart, sequence, state machine, ER/data model, timeline, swimlane, quadrant, radar/spider, polar chart (polar | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) |  |
| `emil-prototype` | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live and promote the one that feels right. | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `enhance-prompt` | Transforms vague UI ideas into polished, Stitch-optimized prompts. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) |  |
| `frontend-design-direction` | Set an ECC-specific frontend design direction for production UI work. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `hallmark` | Design skill for websites and new pages that look designed, not generated. | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | optional TOGETHER_API_KEY for images |
| `image-to-ui` | Recreate an image, screenshot, or mockup as a 1:1 UI implementation. | [uizze/uizze](https://github.com/uizze/uizze) |  |
| `liquid-glass-design` | iOS 26 Liquid Glass design system — dynamic glass material with blur, reflection, and interactive morphing for SwiftUI, UIKit, and WidgetKit. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `pick-ui-library` | Pick the right library for a given frontend task from a curated, opinionated list — numbers, OTP inputs, charts, command menus, virtualization, drag and drop, toasts, state, stylin | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `prototype` | Build a throwaway prototype to answer a design question. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `site-md` | Analyze a project description or site requirements and synthesize a project constitution into SITE.md for the Stitch Build Loop | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) |  |
| `slack-gif-creator` | Knowledge and utilities for creating animated GIFs optimized for Slack. | [anthropics/skills](https://github.com/anthropics/skills) | pip install pillow imageio numpy |
| `stitch-code-to-design` | - Convert frontend code (Vite, React, Angular, Vue, etc.) to a Stitch Design by chaining static HTML extraction, design system extraction, and file upload. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + MCP server; Node and Chrome |
| `stitch-extract-design-md` | - Extract a comprehensive design system (DESIGN.md) directly from frontend source code — React, Vue, Svelte, Angular, plain HTML/CSS, or any web framework. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch MCP server |
| `stitch-extract-static-html` | - Extract self-contained static HTML from a built web application or React components by inlining CSS and images. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Node, Chrome and puppeteer |
| `stitch-generate-design` | - Generate new screens from text prompts or images, edit existing screens with prompts and design system tokens, and generate design variants using Stitch MCP. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + MCP server |
| `stitch-loop` | Teaches agents to iteratively build websites using Stitch with an autonomous baton-passing loop pattern | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + MCP server |
| `stitch-manage-design-system` | - Manage design systems in Stitch using MCP tools. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + MCP server |
| `stitch-upload-to-stitch` | - Upload local assets (images, mockups, extracted HTML, design markdown) to a Stitch project. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + key |
| `taste` | Creative-direction layer for music videos and short-form edits in the angelcore / cloud-trance / hyperpop family — a named-genre aesthetic vocabulary, mood + color + light system,  | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `taste-application` | Generate new video against a distilled style pack and cut it into a finished piece - plan takes from the reference's cut rhythm, generate on fal, grade with the pack's measured LUT | [affaan-m/ecc](https://github.com/affaan-m/ecc) | FAL_KEY + FFmpeg to make new clips |
| `taste-design` | Semantic Design System Skill for Google Stitch. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) |  |
| `theme-factory` | Toolkit for styling artifacts with a theme. | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `ui-demo` | Record polished UI demo videos using Playwright. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | Playwright |
| `ui-design` | Design, build, or improve web and mobile interfaces using real product examples from UIZZE’s 800,000+ web and iOS screens. | [uizze/uizze](https://github.com/uizze/uizze) | uizze.com account |
| `ui-radar` | Find and compare real UI examples from UIZZE’s 800,000+ web and iOS screens. | [uizze/uizze](https://github.com/uizze/uizze) | uizze.com account |
| `uizze-ui` | The official Uizze skill for building and improving UI/UX. | [uizze/uizze](https://github.com/uizze/uizze) | uizze.com account |
| `uupm-banner-design` | Design banners for social media, ads, website heroes, creative assets, and print. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |  |
| `uupm-brand` | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |  |
| `uupm-design` | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, or MuAPI AI), corporate identity program (50 deliverables, C | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | optional GEMINI_API_KEY for images |
| `uupm-design-system` | Token architecture, component specifications, and slide generation. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |  |
| `uupm-ui-styling` | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based visual designs. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |  |

## Animation & motion (`motion`, 34)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `animation-performance` | Keep web animations inside the frame budget — animate composite-only properties, keep motion off the main thread when the page is busy, and find the cause when an animation drops f | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `gestures` | Build drag, swipe, and sheet interactions that track the finger 1:1 and stay interruptible. | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| ★ `gsap-core` | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |  |
| ★ `gsap-scrolltrigger` | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |  |
| ★ `improve-animations` | Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or cheaper mode | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `animate` | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what purpose, which tool, which properties, wh | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `animate-expo` | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which properties, | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `animation-vocabulary` | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its exact term ("the bouncy thing when a popover opens" → Pop in; "the iOS rubber-ba | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `find-animation-opportunities` | Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't. | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `gsap-frameworks` | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |  |
| `gsap-performance` | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |  |
| `gsap-plugins` | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEas | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |  |
| `gsap-react` | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |  |
| `gsap-timeline` | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |  |
| `gsap-utils` | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |  |
| `motion-advanced` | Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and the full API  | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `motion-foundations` | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `motion-patterns` | Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on motion-foundations tokens  | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `remotion` | Generate walkthrough videos from Stitch projects using Remotion with smooth transitions, zooming, and text overlays | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + MCP server; Node |
| `remotion-best-practices` | Router for all Remotion skills | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-captions` | Transcribing, displaying and animating captions | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-create` | Create a new Remotion video | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-docs` | Search Remotion documentation | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-interactivity` | Structure Remotion markup for interactivity | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-maps` | Remotion Map animation knowledge | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-markup` | Content, animation and effects best practices | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-multimedia` | Interacting with Mediabunny | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-render` | Export a Remotion video | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-saas` | Build an app with Remotion | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-studio` | Preview a Remotion video | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `remotion-upgrade` | Upgrade Remotion, and related packages | [remotion-dev/skills](https://github.com/remotion-dev/skills) · from source | git (installed from source) |
| `review-animations` | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `video` | When the user wants to create, generate, or produce video content using AI tools or programmatic frameworks. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | a key for an AI video service, or Node for code-made videos |
| `video-editing` | AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | FFmpeg; optional ELEVENLABS_API_KEY |

## Design templates (HTML pages, decks, posters) (`html`, 35)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| `html-blog-post` | 杂志感长文, 含 masthead、hero、figures、pull quote、作者署名 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-card-twitter` | 推特金句 / 数据卡, 适合配推文 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-competitive-teardown` | 定位图 + 功能矩阵 + 价格对比 + 机会窗口, 把竞品资料转成产品决策报告 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-dashboard` | 固定侧栏 + 顶栏 + KPI 网格 + 1-2 张图 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-data-report` | 把 CSV/Excel/JSON 数据转成漂亮的可视化报告页 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-deck-magazine-web` | 电子杂志 × 电子墨水风, WebGL 流体背景 + 衬线 display | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-deck-pitch` | 10 页融资 deck, 白底 + 蓝紫渐变 hero, traction 柱状, $X.XM ask | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-deck-product-launch` | 暗 hero + 亮内容, 橙→桃 accent, 特性卡 + 定价 + CTA | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-deck-simple` | 通用 horizontal-swipe HTML deck, 不要 magazine 调 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-deck-swiss-international` | 16 列网格 + 单一饱和 accent + 22 个锁死版面 (Klein Blue / Lemon / Mint / Safety Orange) | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-docs-page` | 三栏文档页: 侧导航 + 正文 + 右 TOC | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-email-marketing` | 产品发布邮件, 含 masthead、hero、CTA、规格表, table-fallback | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-exec-briefing-memo` | Decision needed + recommendation + evidence + tradeoffs, 把复杂材料压成可拍板的一页 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-frame-liquid-bg-hero` | WebGL 风流体置换背景 + 顶部叠加金句, 适合视频片头 / landing hero / 海报 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-info-funnel` | 3-6 阶递减漏斗, 突出转化率 / 筛选比例 / 流量损耗。竖图适合 IG Story / 小红书 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-invoice` | 标准发票: 寄件/收件 + 明细 + 税 + 总额 + 付款指引 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-live-dashboard` | Notion 风团队仪表板, KPI + 7 日 sparkline + activity feed + 任务表 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-magazine-poster` | Sunday-paper 风格, 大字 serif headline + 双栏正文 + 编号 sections | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-mobile-app` | 像素级 iPhone 15 Pro 边框, 一屏 app 截图 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-mobile-onboarding` | 三个手机框并排: splash / value-prop / sign-in | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-mockup-device-3d` | iPhone + MacBook 仿 GLTF 静态展架, 屏幕内嵌真实 HTML 内容, 玻璃镜头折射, 360° 转盘构图 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-motion-frames` | 可循环 CSS 动效组合: 旋转环、地球仪、计时器、视差标签 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-poster-hero` | 竖版海报 / 朋友圈分享图, 强视觉冲击 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-pricing-page` | 三档定价 + 特性对比表 + FAQ | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-prototype-web` | 可点击的功能性 Web 原型, 含导航、英雄区、特性区、CTA | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-resume-modern` | 现代极简简历, A4 单页, 适合打印或导出 PDF | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-saas-landing` | 单页 SaaS 落地页, 含 hero/features/social-proof/pricing/CTA | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-social-carousel` | 三张方形卡片轮播, 标题串联, 品牌 mark + 编号 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-social-x-post-card` | 拟真 X 推文卡片 + 互动数据 (likes/reposts/views), 适配视频叠加或图卡分享 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-waitlist-page` | 极简产品预发布落地页, 含邮箱捕获、logo、装饰图层 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-web-proto-brutalist` | Swiss industrial-print 风: 单字 grotesque、巨数字、ASCII 装饰 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-web-proto-editorial` | Editorial-minimalist: 暖色单色 canvas + serif display + grotesque body | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-web-proto-soft` | Apple 调: 银/奶 canvas + 双层斜面卡片 + button-in-button + spring | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-weekly-update` | 6-8 页横向滑动周报: 已发布 / 进行中 / 阻塞 / 指标 / 求助 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |
| `html-wireframe-sketch` | 网格背景 + marker 笔触 + 多 tab + sticky note + scribble 图表 | [nexu-io/html-anything](https://github.com/nexu-io/html-anything) |  |

## Frontend & web dev (`frontend`, 22)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| `accessibility` | Design, implement, and audit accessible UI to WCAG 2.2 Level AA across Web, iOS, and Android — semantic ARIA roles and labels, accessibility traits and hints, focus management, con | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `frontend-a11y` | Accessibility patterns for React and Next.js — semantic HTML, ARIA attributes, form labeling, keyboard navigation, focus management, and screen reader support. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `frontend-patterns` | Frontend development patterns for React, Next.js, state management, performance optimization, and UI best practices. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `frontend-ui-engineering` | Builds production-quality, accessible, responsive user-facing UIs. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `mobile-native` | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website in a browser" from something that feels installed. | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `nextjs-turbopack` | Next.js 16+ and Turbopack guidance — incremental Rust bundling, file-system caching, faster dev startup and HMR, Turbopack vs webpack tradeoffs, and the middleware.ts to proxy.ts f | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `performance-optimization` | Optimizes application performance across frontend, backend, queries, and databases. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `react-patterns` | React 18/19 patterns including hooks discipline, server/client component boundaries, Suspense + error boundaries, form actions, data fetching, state management decision trees, and  | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `react-performance` | React and Next.js performance optimization patterns adapted from Vercel Engineering's React Best Practices (https://github.com/vercel-labs/agent-skills). | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `react-vite-dashboard` | Convert Stitch designs into production React + Vite dashboards with TanStack Query, accessible tokens from DESIGN.md, and Web3-ready patterns (ethers/viem). | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) |  |
| `shadcn-ui` | Expert guidance for integrating and building applications with shadcn/ui components, including component discovery, installation, customization, and best practices. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) |  |
| `stitch-react-components` | - Converts Stitch designs into modular Vite and React components, or syncs/updates existing React components to align with the latest Stitch designs, using system-level networking  | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + MCP server |
| `stitch-react-native` | - Convert Stitch HTML designs to React Native components, or syncs/updates existing native components to align with the latest Stitch designs, using StyleSheet. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch account + MCP server |
| `vercel-composition-patterns` | React composition patterns that scale. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `vercel-optimize` | Use for Vercel cost and performance optimization on deployed projects, especially Next.js, SvelteKit, Nuxt, and limited Astro apps. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `vercel-react-best-practices` | React and Next.js performance optimization guidelines from Vercel Engineering. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `vercel-react-native-skills` | React Native and Expo best practices for building performant mobile apps. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `vercel-react-view-transitions` | Guide for implementing smooth, native-feeling animations using React's View Transition API (`<ViewTransition>` component, `addTransitionType`, and CSS view transition pseudo-elemen | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `vite-patterns` | Vite build tool patterns including config, plugins, HMR, env variables, proxy setup, SSR, library mode, dependency pre-bundling, and build optimization. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `vue-patterns` | Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `web-artifacts-builder` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `write-swift` | How to write modern Swift well — modeling with value types, Swift 6 data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task groups), protoco | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |

## Backend & data (`backend`, 29)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| `api-and-interface-design` | Guides stable API and interface design. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `api-design` | REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate limiting for production APIs. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `backend-patterns` | Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next.js API routes. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `ci-cd-and-automation` | Automates CI/CD pipeline setup. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `database-migrations` | Safe, reversible database migration patterns: forward-only production changes, expand-contract zero-downtime renames, concurrent indexes, batched backfills, and per-tool workflows  | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `deploy-to-vercel` | Deploy applications and websites to Vercel. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `deployment-patterns` | Deployment workflows, CI/CD pipeline patterns, Docker containerization, health checks, rollback strategies, and production readiness checklists for web applications. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `deprecation-and-migration` | Manages deprecation and migration. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `devcontainer-setup` | Creates devcontainers with Claude Code, language-specific tooling (Python/Node/Rust/Go), and persistent volumes. | [trailofbits/skills](https://github.com/trailofbits/skills) | Docker + VS Code or the devcontainer CLI |
| `docker-patterns` | Docker and Docker Compose patterns for local development, hardened CLI installer harnesses, container security, networking, volumes, and multi-service orchestration. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `migration` | Implement reversible compatibility-safe transitions. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `observability-and-instrumentation` | Instruments code so production behavior is visible and diagnosable. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `postgres-patterns` | PostgreSQL database patterns for query optimization, schema design, indexing, and security. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `prisma-cli` | Prisma ORM 7 CLI reference for existing Prisma 7 applications or explicitly selected Prisma 7 workflows. | [prisma/skills](https://github.com/prisma/skills) |  |
| `prisma-client-api` | Prisma Client API reference covering model queries, filters, operators, and client methods. | [prisma/skills](https://github.com/prisma/skills) |  |
| `prisma-compute` | Deploy and operate apps on Prisma Compute with the Prisma 8 CLI. | [prisma/skills](https://github.com/prisma/skills) | optional free Prisma account to deploy |
| `prisma-database-setup` | Deprecated compatibility name for prisma-orm-setup. | [prisma/skills](https://github.com/prisma/skills) |  |
| `prisma-driver-adapter-implementation` | Required reference for Prisma ORM 7 SQL driver adapter work. | [prisma/skills](https://github.com/prisma/skills) |  |
| `prisma-mongodb-upgrade` | Decision and migration guide for Prisma ORM MongoDB projects on v6, which have no upgrade path to v7. | [prisma/skills](https://github.com/prisma/skills) |  |
| `prisma-orm-setup` | Set up Prisma ORM in an application, connect its database, or troubleshoot the connection of an existing Prisma 6, 7, or 8 app. | [prisma/skills](https://github.com/prisma/skills) |  |
| `prisma-patterns` | Prisma ORM patterns for TypeScript backends — schema design, query optimization, transactions, pagination, and critical traps like updateMany returning count not records, $transact | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `prisma-postgres` | Deprecated compatibility name for prisma-postgres-setup. | [prisma/skills](https://github.com/prisma/skills) |  |
| `prisma-postgres-setup` | Obtain or reuse a Prisma Postgres database and connect an application. | [prisma/skills](https://github.com/prisma/skills) | optional free Prisma account (to keep the database) |
| `prisma-upgrade-v7` | Complete migration guide from Prisma ORM v6 to v7 covering all breaking changes. | [prisma/skills](https://github.com/prisma/skills) |  |
| `python-patterns` | Pythonic idioms, PEP 8 standards, type hints, and best practices for building robust, efficient, and maintainable Python applications. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `supabase` | Use when doing ANY task involving Supabase. | [supabase/agent-skills](https://github.com/supabase/agent-skills) | Supabase account (MCP server or CLI sign-in) |
| `supabase-postgres-best-practices` | Postgres best practices maintained by Supabase, for Postgres running anywhere. | [supabase/agent-skills](https://github.com/supabase/agent-skills) |  |
| `vercel-cli-with-tokens` | Deploy and manage projects on Vercel using token-based authentication. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `workers-best-practices` | Cloudflare Workers best practices for production applications. | [cloudflare/skills](https://github.com/cloudflare/skills) | Cloudflare account only to deploy |

## Token & context savers (`tokens`, 35)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `caveman` | Terse caveman voice: answer first, fluff gone, every technical fact kept. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| ★ `context-budget` | Routes live context checks to the native Codex or Claude Code meter without scanning files, and performs a bounded static component audit only when explicitly requested. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| ★ `graphify` | Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, where the question should be treated as a gr | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | graphifyy (`-SetupGraphify`) |
| ★ `ponytail` | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read. | [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) |  |
| ★ `strategic-compact` | Suggests manual context compaction at logical intervals to preserve context through task phases rather than arbitrary auto-compaction. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| ★ `token-budget-advisor` | Offer a choice of response depth (25%/50%/75%/100%) with token estimates before answering, then answer at that level. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `cavecrew` | When to delegate to `cavecrew-investigator` (locate code), `cavecrew-builder` (1-2 file edit) or `cavecrew-reviewer` (diff review) instead of working inline or using `Explore`. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `caveman-commit` | Write a Conventional Commits message compressed to intent only. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `caveman-compress` | Compress a memory file such as CLAUDE.md or a todo list into caveman format to save input tokens, keeping a readable backup. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Claude Code CLI or ANTHROPIC_API_KEY |
| `caveman-discover` | Find and label every LLM workflow in the repository so Caveman Cloud groups spend by workflow instead of one bucket. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `caveman-explore` | Read-only repository explorer for cold-start orientation, broad cross-file localization, or when a direct search failed. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `caveman-help` | Quick-reference card for the three caveman skills and their commands. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `caveman-learn` | Act on a Caveman learn report - review the ranked token sinks, apply cost-lowering fixes with per-edit consent, and report what those fixes returned. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `caveman-manage` | Inspect Caveman Cloud's experiment lifecycle and block unsafe execution. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Caveman account + signed-in CLI |
| `caveman-optimize` | Turn a Caveman optimization observation into an operator-chosen candidate with a paired baseline evaluation. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Caveman account + signed-in CLI |
| `caveman-setup` | Wire a repository through the Caveman Cloud gateway so every LLM request is measured, with no behavior change. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Caveman Cloud account (CAVE_API_KEY) + your AI provider's key |
| `caveman-stats` | Show recorded output and cache-read token usage and mode attribution for the current Claude Code session, or locate the host's native usage report. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `context-engineering` | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when you need to configure rules files and cont | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `cost-aware-llm-pipeline` | Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `investigate-first` | Diagnose ambiguous failures before editing. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `iterative-retrieval` | Pattern for progressively refining context retrieval to solve the subagent context problem. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `lean-build` | Build feature work with high overbuilding risk. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `megacave` | Caveman in Classical Chinese: 文言文 register, far fewer characters, technical terms verbatim. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `ponytail-audit` | Quality audit of a whole repo: bugs, security holes, what breaks under real load, risky code without tests, slow paths, and what to delete, merge or split. | [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) |  |
| `ponytail-debt` | List every `shortcut:` comment (and older `ponytail:` ones) as a debt ledger. | [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) |  |
| `ponytail-gain` | Show ponytail's measured savings (code, cost, speed) from the benchmark. | [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) |  |
| `ponytail-help` | Quick reference for ponytail levels, skills and commands. | [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) |  |
| `prompt-caching-strategy` | - Optimize LLM prompt caching hit rate to reduce API costs and improve latency. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `regex-vs-llm-structured-text` | Decision framework for parsing structured text (quizzes, forms, invoices, receipts, tables) with a hybrid regex-first pipeline — regex extraction handles 95%+ cheaply, a confidence | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `safe-refactor` | Restructure code while preserving behavior. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `search-first` | Research-before-coding workflow: search npm/PyPI, MCP servers, skills, and GitHub for existing tools before writing custom code, then adopt, extend, or build. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `slicing-code-context` | Selects bounded, graph-informed source slices with Trailmark and delegates focused code analysis or patch-proposal work to a smaller subagent. | [trailofbits/skills](https://github.com/trailofbits/skills) | uv (it downloads Trailmark) |
| `surgical-patch` | Fix bugs and small behavior changes at the narrowest responsible layer. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `ultracave` | Caveman at maximum compression: fragments, one word when one word is enough, each fact once. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `verify-and-stop` | Prove existing work meets acceptance conditions without expanding scope. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |

## Workflow & planning (`workflow`, 54)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `brainstorming` | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in software or out of it (a | [obra/superpowers](https://github.com/obra/superpowers) |  |
| ★ `chief-of-staff` | Pursue a long-running goal in a single session by co-ordinating subagents. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| ★ `executing-plans` | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available | [obra/superpowers](https://github.com/obra/superpowers) |  |
| ★ `grill-me` | A relentless interview to sharpen a plan or design. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| ★ `karpathy-guidelines` | Behavioral guidelines to reduce common LLM coding mistakes. | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) · from source | git (installed from source) |
| ★ `planning-with-files` | Persistent file-based planning for multi-step AI-agent work. | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) |  |
| `ask-matt` | Ask which skill or flow fits your situation. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `click-path-audit` | Trace every user-facing button/touchpoint through its full state change sequence to find bugs where functions individually work but cancel each other out, produce wrong final state | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `code-simplification` | Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `code-tour` | Create CodeTour `.tour` files — persona-targeted, step-by-step walkthroughs with real file and line anchors. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `codebase-design` | Shared vocabulary for designing deep modules. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `coding-standards` | Baseline cross-project coding conventions for naming, readability, immutability, and code-quality review. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `constraint-driven-development` | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `contract-first` | Coordinate frontend/backend or service-to-service work through one authoritative machine-checkable contract (OpenAPI, AsyncAPI, Protocol Buffers, or JSON Schema), with generated co | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `domain-modeling` | Build and sharpen a project's domain model. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `doubt-driven-development` | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `error-handling` | Patterns for robust error handling across TypeScript, Python, and Go. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `finishing-a-development-branch` | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `folder-structure-designer` | Design a shallow folder structure people actually file into: a one-sentence rule for each folder, an inbox for the undecided, file naming rules and a gentle plan for the old mess. | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) |  |
| `git-guardrails-claude-code` | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `git-workflow` | Git workflow patterns including branching strategies, commit conventions, keeping history clean and readable, tidying local commits before merging, merge vs rebase, conflict resolu | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `git-workflow-and-versioning` | Structures git workflow practices. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `github-ops` | GitHub repository operations, automation, and management. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | GitHub CLI (gh), signed in |
| `google-workspace-ops` | Operate across Google Drive, Docs, Sheets, and Slides as one workflow surface for plans, trackers, decks, and shared documents. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | a Google Drive connector |
| `grilling` | Grill the user relentlessly about a plan, decision, or idea. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `icm-architect` | Turn a process, a body of knowledge or a messy folder into a workspace an AI agent can run: numbered steps, one clear job per folder, and a check after each step. | [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | Python 3 (optional, for its checking scripts) |
| `idea-refine` | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `implement` | Implement a piece of work based on a spec or set of tickets. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `implement-spec` | Implement the result of /to-spec and /to-tickets in code. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `improve-codebase-architecture` | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `incremental-implementation` | Delivers changes incrementally in thin, verifiable slices. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `interview-me` | Extracts what the user actually wants instead of what they think they should want. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `loop-me` | Grill me about specs for the workflows I want to build, within this workspace. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `migrate-to-shoehorn` | Migrate test files from `as` type assertions to @total-typescript/shoehorn. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `planning-and-task-breakdown` | Breaks work into ordered tasks. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `pr` | Use when writing a PR body. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `product-lens` | Validate the why before building through four product diagnostics — a YC-style product diagnostic that produces PRODUCT-BRIEF.md with a go/no-go recommendation, a founder review sc | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `production-audit` | Local-evidence production readiness audit for shipped apps, pre-launch reviews, post-merge checks, and "what breaks in prod?" questions without sending repo data to an external aud | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `repo-scan` | Audits a codebase across C/C++, Java/Android, iOS and web in one pass: how much code is really yours, what is third-party or dead weight, and a verdict for every module (keep, merge, rebuild, retire). | [haibindev/repo-scan](https://github.com/haibindev/repo-scan) | Python 3 |
| `retro` | Conduct a retrospective on a coding session. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `scaffold-exercises` | Create exercise directory structures with sections, problems, solutions, and explainers that pass linting. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `setup-pre-commit` | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `setup-ts-deep-modules` | Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `source-driven-development` | Grounds every implementation decision in official documentation. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `spec-driven-development` | Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists yet. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `teach` | Teach the user a new skill or concept, within this workspace. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `to-questionnaire` | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `to-spec` | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `to-tickets` | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one fi | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `triage` | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `using-git-worktrees` | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git w | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `using-superpowers` | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `wait-what` | Stop. That last message did not land: re-pitch it. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `wayfinder` | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the dest | [mattpocock/skills](https://github.com/mattpocock/skills) |  |

## Testing, debugging & code review (`testing`, 34)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `requesting-code-review` | Use when completing tasks, implementing major features, or before merging to verify work meets requirements | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `statechart` | Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid. | [cursor/plugins](https://github.com/cursor/plugins) | Node 22.18+; Java and TLC, or Lean v4.34.1 |
| ★ `systematic-debugging` | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | [obra/superpowers](https://github.com/obra/superpowers) |  |
| ★ `test-driven-development` | Use when implementing any feature or bugfix, before writing implementation code | [obra/superpowers](https://github.com/obra/superpowers) |  |
| ★ `verification-before-completion` | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any succ | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `addyosmani-test-driven-development` | Drives development with tests using the red-green-refactor loop. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `antislop-code` | Code comment hygiene for AI coding agents: remove generic AI-slop comments, keep the valuable ones, never touch the code. | [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) |  |
| `break-ui` | Try to break a piece of UI by feeding it worst-case data — long names, unbreakable emails, one-letter names, missing fields, huge counts, zero items, long labels, non-Latin text, e | [emilkowalski/skills](https://github.com/emilkowalski/skills) |  |
| `browser-testing-with-devtools` | Tests in real browsers via Chrome DevTools MCP. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Chrome + Chrome DevTools MCP server (`npx chrome-devtools-mcp@latest`) |
| `caveman-evidence-review` | Read-only review of Caveman Cloud evidence: cost, Cave Score, workflows, traces, latency, errors, routing, savings. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `caveman-review` | Compressed code review - one line per finding with location, problem and fix. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |  |
| `code-review` | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `code-review-and-quality` | Conducts multi-axis code review. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `coverage-analysis` | Measures and interprets what a fuzzing campaign actually reaches, using llvm-cov, lcov, or a fuzzer's own coverage output. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `debugging-and-error-recovery` | Guides systematic root-cause debugging. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `diagnosing-bugs` | Diagnosis loop for hard bugs and performance regressions. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `diagnosing-superpowers` | Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, "it took too lo | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `differential-review` | Performs security-focused differential review of code changes. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `e2e-testing` | Playwright E2E testing patterns, Page Object Model, configuration, CI/CD integration, artifact management, and flaky test strategies. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `mutation-testing` | Configures mewt or muton campaigns, analyzes surviving mutants, and investigates bugs exposed by testing gaps. | [trailofbits/skills](https://github.com/trailofbits/skills) | mewt or muton CLI |
| `patching-bugs` | Use when a known bug or falsifiable bug hypothesis in a local codebase needs a patch commit and reviewable proof report. | [trailofbits/skills](https://github.com/trailofbits/skills) | uv, or Python 3.13+; Mac, Linux or WSL for its regression hunt |
| `ponytail-review` | Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fast enough, and is every line needed. | [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) |  |
| `property-based-testing` | Writes, reviews, and debugs property-based tests — Hypothesis, fast-check, proptest, jqwik, rapid, and Echidna or Medusa for Solidity invariants. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `react-testing` | React component testing with React Testing Library, Vitest/Jest, MSW for network mocking, accessibility assertions with axe, and the decision boundary between component tests and P | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `receiving-code-review` | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verificati | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `reproduce-bug` | Use when a named runtime or compiler bug in a local repository needs independent reproduction. | [trailofbits/skills](https://github.com/trailofbits/skills) | uv, or Python 3.13+ |
| `review-walkthrough` | Generates an interactive HTML walkthrough for reviewing code changes. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `second-opinion` | Gets independent code reviews from Codex or Antigravity for uncommitted changes, branch diffs, and commits. | [trailofbits/skills](https://github.com/trailofbits/skills) | Codex CLI or Antigravity CLI, signed in |
| `tdd` | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `tdd-workflow` | Test-driven development workflow: write a failing test first, watch it fail, implement the smallest change to green, then refactor with 80%+ coverage across unit, integration, and  | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `testing-handbook-generator` | Generates Claude Code skills from the Trail of Bits Testing Handbook (appsec.guide), analyzing handbook pages and emitting SKILL.md files with the structure each skill type require | [trailofbits/skills](https://github.com/trailofbits/skills) | uv |
| `validate-bug` | Use when a bug PoC package needs an independent rerun and judgment before patching. | [trailofbits/skills](https://github.com/trailofbits/skills) | uv, or Python 3.13+ |
| `verification-loop` | Run a six-phase verification of a Claude Code session's work — build, type check, lint, tests with coverage, security grep, and diff review — then produce a PASS/FAIL verification  | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `webapp-testing` | Toolkit for interacting with and testing local web applications using Playwright. | [anthropics/skills](https://github.com/anthropics/skills) |  |

## Security (`security`, 27)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `reverse-engineer-anything` | Reverse engineer native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA (Reverse Engineer Anything). | [morluto/rea](https://github.com/morluto/rea) | REA MCP server (npx rea-agents setup), Node 22.23+ |
| ★ `security-review` | Use this skill when adding authentication, handling user input, working with secrets, creating API endpoints, or implementing payment/sensitive features. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `agentic-actions-auditor` | Audits GitHub Actions workflows for security vulnerabilities in AI agent integrations including Claude Code Action, Gemini CLI, OpenAI Codex, and GitHub AI Inference. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `audit-context-building` | Understand a codebase before looking for bugs in it - what each function assumes, what it guarantees, and what it depends on elsewhere. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `audit-prep-assistant` | Prepares codebases for security review using Trail of Bits' checklist. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `code-improver` | Runs an autonomous review-and-fix improvement loop over any code target — a skill, plugin, module, or directory — using a reviewer the user names: any installed skill or agent. | [trailofbits/skills](https://github.com/trailofbits/skills) | Claude Code (it runs a Claude Code workflow); uv |
| `code-maturity-assessor` | Systematic code maturity assessment using Trail of Bits' 9-category framework. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `codeql` | - Scans a codebase for security vulnerabilities using CodeQL's interprocedural data flow and taint tracking analysis. | [trailofbits/skills](https://github.com/trailofbits/skills) | CodeQL CLI, jq, uv |
| `diagramming-code` | Generates Mermaid diagrams from Trailmark code graphs. | [trailofbits/skills](https://github.com/trailofbits/skills) | uv (it downloads Trailmark) |
| `entry-point-analyzer` | Analyzes smart contract codebases to identify state-changing entry points for security auditing. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `gh-cli` | Enforces authenticated gh CLI workflows over unauthenticated curl, WebFetch, and MCP fetch patterns. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `github-triage` | Triages a repository's open GitHub issues and pull requests via the gh CLI. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `guidelines-advisor` | Smart contract development advisor based on Trail of Bits' best practices. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `modern-python` | Configures Python projects with modern tooling (uv, ruff, ty). | [trailofbits/skills](https://github.com/trailofbits/skills) | uv |
| `open-sourcing` | This skill should be used when the user asks to "open source this project", "prepare this repository for public release", "make this repo public", "check open-source readiness", "c | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `pr-improver` | Runs an autonomous review-and-fix improvement loop over the current branch's changes until a PR review comes back clean, scoped mechanically to the directories the branch touched. | [trailofbits/skills](https://github.com/trailofbits/skills) | Claude Code + the pr-review-toolkit plugin; uv |
| `sarif-parsing` | - Parses and processes SARIF files from static analysis tools like CodeQL, Semgrep, or other scanners. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `secure-workflow-guide` | Guides through Trail of Bits' 5-step secure development workflow. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `security-and-hardening` | Hardens code against vulnerabilities. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `security-audit` | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) |  |
| `security-scan` | Scan your Claude Code configuration (.claude/ directory) for security vulnerabilities, misconfigurations, and injection risks using AgentShield. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | Node.js |
| `semgrep` | - Runs a Semgrep security scan over a codebase: detects languages, selects rulesets, presents the plan for explicit approval, then runs every approved ruleset through scripts/run-s | [trailofbits/skills](https://github.com/trailofbits/skills) | Semgrep CLI, uv |
| `semgrep-rule-creator` | Creates custom Semgrep rules for detecting security vulnerabilities, bug patterns, and code patterns. | [trailofbits/skills](https://github.com/trailofbits/skills) | Semgrep CLI |
| `sharp-edges` | Identifies error-prone APIs, dangerous configurations, and footgun designs that enable security mistakes. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `spec-to-code-compliance` | Check code against the documentation that specifies it - which requirements hold, which the code contradicts, which are absent, and what the code does that no document mentions. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |
| `supply-chain-risk-auditor` | Audits a project's dependencies for supply-chain risk: version-matched advisories for direct dependencies and the full lockfile tree, abandoned or archived upstreams, npm publisher | [trailofbits/skills](https://github.com/trailofbits/skills) | uv; GitHub CLI sign-in recommended |
| `variant-analysis` | Hunts for the other instances of a bug already found — the variants of one root cause across a codebase. | [trailofbits/skills](https://github.com/trailofbits/skills) |  |

## Marketing & growth (`marketing`, 48)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `cro` | When the user wants to optimize, improve, or increase conversions on any marketing page or form — including homepage, landing pages, pricing pages, feature pages, lead capture form | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| ★ `marketing-psychology` | When the user wants to apply psychological principles, mental models, or behavioral science to marketing. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| ★ `pricing` | When the user wants help with pricing decisions, packaging, or monetization strategy. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `ab-testing` | When the user wants to plan, design, or implement an A/B test or experiment, or build a growth experimentation program. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `analytics` | When the user wants to set up, improve, or audit analytics tracking and measurement. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `attribution` | When the user wants to figure out which marketing actually drives conversions and revenue, choose or interpret an attribution model, or reconcile conflicting numbers across tools. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `churn-prevention` | When the user wants to reduce churn, build cancellation flows, set up save offers, recover failed payments, or implement retention strategies. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `co-marketing` | When the user wants to find co-marketing partners, plan joint campaigns, or brainstorm partnership opportunities. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `codebase-onboarding` | Analyze an unfamiliar codebase and generate a structured onboarding guide with architecture map, key entry points, conventions, and a starter CLAUDE.md. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `cold-email` | Write and run B2B cold outbound that gets replies, from cold emails and follow-ups to sending setup, LinkedIn, multichannel cadences, and reply handling. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `community-marketing` | Build and leverage online communities to drive product growth and brand loyalty. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `competitive-report-structure` | Assemble scored competitor profile cards (from benchmark-methodology) into a decision-grade competitive report with landscape map, competitor tiers, benchmarking matrix, white-spac | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `content-engine` | Create platform-native content systems for X, LinkedIn, TikTok, YouTube, newsletters, and repurposed multi-platform campaigns. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `content-strategy` | When the user wants to plan a content strategy, decide what content to create, or figure out what topics to cover. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `conversion-tracking` | Set up, audit, verify, or fix website conversion tracking. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `crosspost` | Multi-platform content distribution across X, LinkedIn, Threads, and Bluesky. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `email-ops` | Evidence-first mailbox triage, drafting, send verification, and sent-mail-safe follow-up workflow for ECC. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | a Gmail connector |
| `emails` | When the user wants to create or optimize an email sequence, drip campaign, automated email flow, or lifecycle email program. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `events` | When the user wants to plan, run, sponsor, speak at, or get pipeline from events — webinars, conferences, trade shows, meetups, dinners, workshops, virtual summits, or user confere | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `free-tools` | When the user wants to plan, evaluate, or build a free tool for marketing purposes — lead generation, SEO value, or brand awareness. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `image` | When the user wants to create, generate, edit, or optimize images for marketing — blog heroes, social graphics, product mockups, profile banners, listing visuals, or brand assets. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | a key for one image service, or an image connector |
| `influencer-marketing` | When the user wants to run influencer, creator, or ambassador partnerships to promote their product — finding and vetting partners, structuring deals, briefing creators, disclosure | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `investor-materials` | Create and update pitch decks, one-pagers, investor memos, accelerator applications, financial models, and fundraising materials. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `launch` | When the user wants to plan a product launch, feature announcement, or release strategy. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `lead-intelligence` | AI-native lead intelligence and outreach pipeline. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | APOLLO_API_KEY, EXA_API_KEY; X developer keys for the X part |
| `lead-magnets` | When the user wants to create, plan, or optimize a lead magnet for email capture or lead generation. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `marketing-campaign` | End-to-end marketing campaign planning and execution. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `marketing-council` | When the user wants multiple expert perspectives on a marketing question — a simulated board of advisors staffed by legendary marketers (Seth Godin, David Ogilvy, Eugene Schwartz,  | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `marketing-ideas` | When the user needs marketing ideas, inspiration, or strategies for their SaaS or software product. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `marketing-loops` | When the user wants to set up a recurring, self-running marketing workflow — a repeatable loop an AI agent runs on a cadence (weekly, daily, on a trigger) rather than a one-off tas | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `marketing-plan` | When the user needs a comprehensive marketing plan for a client, a company they advise, or their own product. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `offers` | When the user wants to design, construct, or improve an offer — the thing they actually sell — including value framing, bonus stacking, guarantee design, scarcity/urgency, naming,  | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `onboarding` | When the user wants to optimize post-signup onboarding, user activation, first-run experience, or time-to-value. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `paywalls` | When the user wants to create or optimize in-app paywalls, upgrade screens, upsell modals, or feature gates. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `popups` | When the user wants to create or optimize popups, modals, overlays, slide-ins, or banners for conversion purposes. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `product-marketing` | When the user wants to create or update their product marketing context document. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `prospecting` | When the user wants to find, qualify, and build a list of prospects to reach out to, across B2B SaaS, general B2B, or local small businesses. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `public-relations` | When the user wants help with public relations, earned media, press coverage, journalist outreach, or media strategy (not pull requests). | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `reddit-automation` | Find Reddit threads where people are genuinely asking for what you offer, then draft short, genuinely helpful replies — disclosing your affiliation honestly and naming your product | [flowkit-labs/skills](https://github.com/flowkit-labs/skills) |  |
| `referrals` | When the user wants to create, optimize, or analyze a referral program, affiliate program, or word-of-mouth strategy. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `reverse-engineer-marketing` | Reconstruct how a company grew from public data and identify weaknesses and marketing opportunities. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Node.js 18+; optional paid data keys |
| `revops` | When the user wants help with revenue operations, lead lifecycle management, or marketing-to-sales handoff processes. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `sales-enablement` | When the user wants to create sales collateral, pitch decks, one-pagers, objection handling docs, or demo scripts. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `shipping-and-launch` | Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place before shipping. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `signup` | When the user wants to optimize signup, registration, account creation, or trial activation flows. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `sms` | When the user wants to plan, build, or optimize SMS, MMS, or WhatsApp marketing — including welcome flows, abandoned cart texts, post-purchase, win-back, promotional sends, or tran | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `social` | When the user wants help creating, scheduling, or optimizing social media content for LinkedIn, Twitter/X, Instagram, TikTok, or Facebook, or wants to do social listening and engag | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `social-publisher` | Agent-driven scheduling and publishing of social media posts across 13 platforms via SocialClaw. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | SocialClaw account (SC_API_KEY) |

## Sales (`sales`, 12)

The [Closer](https://github.com/Jakeschincariol/closer-skill) suite: 11 skills that share one CRM file (`closer/pipeline.json`) in your project folder. Install them together with `./install.sh --add sales`. Every email, invite and contract waits for your "yes" before it goes out. Connect Claude's Gmail and Google Calendar connectors so messages go out from your own accounts, and run `/pipeline init` first in a project folder. `draft-outreach` is a separate sales skill: it drafts outreach and does not send, enroll, or change a CRM record without an explicit yes.

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `contract-writer` | Turns what was agreed on the call into a plain-English services agreement and PDF, and sends it only after your yes. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| `draft-outreach` | Draft a personalized outreach email or multi-touch sequence. Draft-only until the user explicitly approves a send, a sequence enrollment, or a CRM change. | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | optional email or CRM connector; explicit approval before any send, sequence add, or CRM write |
| ★ `follow-up` | Keeps following up until a call is booked, then stops: drafts each follow-up, waits for your yes, stops at the first "no". | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| ★ `forecaster` | Tells you what you'll close this month: commit, likely and best case, deal by deal. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| ★ `pipeline` | The deal board (CRM) the other ten Closer skills share: contacts, deals, stages, every email and call, next steps. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| ★ `proposal-writer` | Turns the call into a priced proposal the same day, with two or three clearly priced options. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| ★ `prospector` | Finds local businesses from public listings, checks each one's website for the gap you fix, and drafts cold emails that wait for your yes. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| ★ `record-keeper` | Logs every email and call to the board from your inbox and call notes, so you never update a CRM by hand. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | a Gmail connector, or pasted emails |
| ★ `researcher` | Reads a prospect's public website before the call and writes a one-page brief. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |
| ★ `sales-coach` | Reads your sales call's live captions and suggests what to say when an objection comes up, plus a post-call review. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | pasted transcript works anywhere; live coaching needs Meet + Claude in Chrome |
| ★ `scheduler` | Turns "Thursday at 2 works" into a calendar invite with a Meet link, checking for clashes first. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Google Calendar and Gmail connectors, or a calendar file |
| ★ `win-back` | Brings back deals that went quiet, with one well-timed try per deal. | [Jakeschincariol/closer-skill](https://github.com/Jakeschincariol/closer-skill) | Python 3.8+; Gmail + Google Calendar connectors recommended; install all 11 together |

## SEO (`seo`, 43)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `ai-seo` | When the user wants to optimize content for AI search engines, get cited by LLMs, or appear in AI-generated answers. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| ★ `seo-audit` | When the user wants to audit, review, or diagnose SEO issues on their site. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `aso` | When the user wants to audit or optimize an App Store or Google Play listing. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `claude-seo-seo-audit` | Run a full-site SEO audit and return a scored, prioritized report. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (run the `seo` skill's setup once) |
| `directory-submissions` | When the user wants to submit their product to startup, SaaS, AI, agent, MCP, no-code, or review directories for backlinks, domain rating, and discovery. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `ecc-seo` | Audit, plan, and implement SEO improvements across technical SEO, on-page optimization, structured data, Core Web Vitals, and content strategy. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `iannuttall-seo` | Free Google Search Console MCP server and CLI for AI agents. | [iannuttall/seo](https://github.com/iannuttall/seo) | Node; `npx seo login` for your Search Console data |
| `link-building` | When the user wants to earn backlinks or third-party mentions that lift rankings and AI citations. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `programmatic-seo` | When the user wants to create SEO-driven pages at scale using templates and data. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `schema` | When the user wants to add, fix, or optimize schema markup and structured data on their site. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `seo` | Comprehensive SEO analysis for any website or business type. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (run its setup once); Pango for PDF reports |
| `seo-agentic` | Audit and fix agent readiness: the Lighthouse Agentic Browsing fraction, accessibility tree for agents, robots.txt and Content-Signal for AI agents, WAF treatment of agent traffic, | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup); optional free Google key |
| `seo-ahrefs` | Ahrefs API analyst (extension). | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Ahrefs paid plan + MCP server |
| `seo-backlinks` | Analyze a site's backlink profile, anchors, toxic signals, competitors, gaps, and disavow candidates. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup); free Moz API key; optional DataForSEO credit |
| `seo-bing` | Bing Webmaster Tools + IndexNow extension. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | BING_WEBMASTER_API_KEY; INDEXNOW_KEY (you make it up) |
| `seo-cluster` | Cluster keywords by SERP overlap and design hub-and-spoke content architecture with internal links. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-competitor-pages` | Generate SEO-optimized competitor comparison and alternatives pages. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) |  |
| `seo-content` | Evaluate page content for usefulness, E-E-A-T, readability, thinness, and AI citation readiness, plus last-mile draft cleanup (AI-typical phrasing and invisible Unicode watermark c | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-content-brief` | Generate competitive SEO content briefs with per-section word counts, competitor scoring, keyword placement guidance, and page-type templates. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) |  |
| `seo-dataforseo` | Live SEO data via DataForSEO MCP server: SERP analysis, keyword research (volume, difficulty, intent, trends), backlink profiles, on-page analysis, competitor and content analysis, | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | DataForSEO account with credit + MCP server |
| `seo-drift` | SEO drift monitoring: capture baselines of SEO-critical elements, detect changes, and track regressions over time. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-ecommerce` | Analyze ecommerce SEO across product pages, product schema, Shopping visibility, marketplace signals, and keyword gaps. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup); optional DataForSEO credit |
| `seo-firecrawl` | Full-site crawling, scraping, and site mapping via Firecrawl MCP. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Firecrawl MCP server; free sign-in for whole-site crawls |
| `seo-flow` | FLOW framework integration: evidence-led SEO using the Find → Leverage → Optimize → Win loop. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup; only to refresh its prompts) |
| `seo-geo` | Audit and improve content for AI Overviews and answer engines, including citability, entity clarity, crawler access, brand signals, and passage structure. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-google` | Google SEO APIs: Search Console (Search Analytics, URL Inspection, Sitemaps), PageSpeed Insights v5, CrUX field data with 25-week history, Indexing API v3, and GA4 organic traffic. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Google API key; service account for Search Console and Analytics |
| `seo-hreflang` | Hreflang and international SEO audit, validation, and generation. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-image-gen` | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photography, infographics. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Google AI Studio key with billing + nanobanana MCP server |
| `seo-images` | Image optimization analysis for SEO and performance. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-local` | Audit local SEO, including Google Business Profile, NAP consistency, citations, reviews, local schema, location pages, and multi-location structure. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) |  |
| `seo-maps` | Maps intelligence for local SEO: geo-grid rank tracking, GBP profile auditing via API, review intelligence across Google/Tripadvisor/Trustpilot, cross-platform NAP verification, co | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | nothing for the basics; DataForSEO credit for rank grids |
| `seo-matomo` | Matomo Reporting API extension. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | your own Matomo site + MATOMO_API_TOKEN |
| `seo-page` | Analyze one supplied URL across on-page, content, technical metadata, schema, images, and performance. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-plan` | Strategic SEO planning for new or existing websites. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) |  |
| `seo-profound` | Profound LLM citation tracker (extension). | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Profound Enterprise contract + API key |
| `seo-programmatic` | Programmatic SEO planning and analysis for pages generated at scale from data sources. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-schema` | Detect, validate, or generate Schema.org JSON-LD for a supplied page or entity. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-seranking` | SE Ranking AI visibility analyst (extension). | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | SE Ranking account + SERANKING_API_KEY |
| `seo-sitemap` | Analyze existing XML sitemaps or generate new ones with industry templates. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-sxo` | Diagnose search-experience and intent mismatches using SERP page types, user stories, and persona scoring. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-technical` | Audit technical SEO across crawlability, indexability, security, URLs, mobile, Core Web Vitals, rendering, structured data, and IndexNow. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Python 3.11+ (`seo` setup) |
| `seo-unlighthouse` | Multi-page Lighthouse audit via the MIT-licensed Unlighthouse CLI. | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Node 18+; Python 3.11+ (`seo` setup) |
| `site-architecture` | When the user wants to plan, map, or restructure their website's page hierarchy, navigation, URL structure, or internal linking. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |

## Paid ads (`ads`, 37)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `ai-ads-strategist` | Full paid-ads strategy from one URL: 5 parallel agents score ad readiness and build personas, copy, funnel, budget and a PDF report. 15 commands in one skill. | [zubair-trabzada/ai-ads-claude](https://github.com/zubair-trabzada/ai-ads-claude) | Python 3 + reportlab (PDF report only) |
| `ad-creative` | When the user wants to generate, iterate, or scale ad creative — headlines, descriptions, primary text, or full ad variations — for any paid advertising platform. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `ads` | When the user wants help with paid advertising campaigns on Google Ads, Meta (Facebook/Instagram), LinkedIn, Twitter/X, or other ad platforms. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `ads-amazon` | Audit Amazon Ads profiles, regions, Sponsored Products, Sponsored Brands, Sponsored Display, DSP, portfolios, targeting, search terms, retail readiness, creative, budgets, ACOS, TA | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-apple` | Audit Apple Ads measurement, AdServices and AdAttributionKit, campaign and keyword structure, Search Match, App Store placements, custom product pages, bidding, budgets, MMP reconc | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-attribution` | Audit cross-platform attribution, conversion definitions, reporting windows, GA4, AdServices and AdAttributionKit, MMPs, browser and server events, offline conversions, and platfor | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-audit` | Run a source-grounded paid-advertising audit for one or more of Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Reddit, Pinterest, Snapchat, and X. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-budget` | Plan and review paid-media budgets, bidding, pacing, marginal return, targets, constraints, and allocation across supported platforms. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-competitor` | Research competitor paid-ad presence, messaging, creative, formats, landing pages, keyword and auction signals, transparent ad libraries, and strategic gaps across supported platfo | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-create` | Create source-grounded paid-ad campaign concepts, messaging, copy, creative briefs, and production plans from a validated brand profile, campaign objective, platform requirements,  | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-creative` | Audit paid-ad copy, images, video, hooks, concepts, format coverage, platform-native fit, message match, creative fatigue, accessibility, and policy across supported platforms. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-dna` | Extract a public-safe brand and offer profile for paid advertising from an authorized website and operator input. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-generate` | Generate paid-ad image assets from a validated creative brief and brand profile using an explicitly configured image provider. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | an image service with a key or credits |
| `ads-google` | Audit Google Ads measurement, Search, Shopping, Performance Max, Demand Gen, YouTube-linked inventory, keywords and search terms, negative-keyword generation or review, creative as | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-landing` | Audit paid-ad landing pages for message match, mobile experience, performance, accessibility, trust, forms, consent, tracking, security, and conversion friction. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | Python 3 + requests (page fetcher) |
| `ads-launch` | Draft or explicitly apply a paid-ad campaign launch through Claude Ads capability-gated adapters. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-linkedin` | Audit LinkedIn Ads measurement, Insight Tag and conversions, professional audiences, lead generation, ABM, creative, bidding, budgets, pacing, automation, and policy. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-math` | Calculate and model paid-media CPA, CPL, CPC, CPM, ROAS, MER, break-even targets, contribution margin, LTV:CAC, impression-share opportunity, budgets, forecasts, and experiment eco | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-meta` | Audit Meta Ads measurement, Pixel and Events Manager, attribution, Facebook and Instagram creative, audiences, placements, automation, budgets, account structure, and policy. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-microsoft` | Audit Microsoft Advertising measurement, UET, search and audience campaigns, Google imports, syndication, keywords, creative, bidding, budgets, Copilot inventory, and policy. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-monitor` | Monitor paid-ad account pacing, delivery, performance, creative fatigue, tracking, policy, and data quality across supported platforms. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-optimize` | Diagnose and draft or explicitly apply paid-ad optimizations using evidence, financial constraints, experiments, and capability-gated adapters. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-photoshoot` | Generate rights-cleared paid-ad product photography variants from an authorized source image and validated brand profile. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | an image service with a key or credits |
| `ads-pinterest` | Audit Pinterest Ads measurement, Pinterest Tag and Conversions API, catalog and shopping readiness, visual creative, audiences, Performance+ intent, budgets, brand safety, and repo | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-plan` | Create a professional paid-advertising strategy covering objectives, economics, platform selection, campaign architecture, audiences, budget, creative, measurement, experiments, go | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-reddit` | Audit Reddit Ads measurement, campaign structure, community and interest targeting, creative-native fit, catalog advertising, budgets, brand safety, and reporting. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-report` | Render Markdown, HTML, or PDF paid-advertising reports from a validated Claude Ads JSON run bundle. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-research` | Refresh Claude Ads platform, API, policy, regulation, benchmark, issue, pull-request, fork, and repository evidence. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-server-side-tracking` | Audit server-side paid-media measurement including server-side tag management, platform conversion APIs, event taxonomy, browser/server deduplication, consent, hashing, data qualit | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-setup` | Set up a paid-media client, account, data-source, privacy, and mutation-guardrail profile for Claude Ads. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | Python 3.11+; optional ad-platform API tokens |
| `ads-snapchat` | Audit Snapchat Ads measurement, Snap Pixel and Conversions API, mobile and app campaigns, creative, AR and catalog formats, audiences, budgets, brand safety, and reporting. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-test` | Design and evaluate paid-ad experiments with hypotheses, randomization units, sample-size and duration assumptions, guardrails, platform experiment tools, analysis, and decision ru | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-tiktok` | Audit TikTok Ads measurement, Pixel, mobile-first creative, audiences, Smart+, Shop and commerce campaigns, bidding, budgets, pacing, attribution, and policy. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-validate` | Validate Claude Ads contracts, scoring inputs, run bundles, capabilities, source freshness, safety, installation, uninstall, or release readiness. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-x` | Audit X Ads measurement, X Pixel and Conversions API, campaign objectives, keyword and conversation targeting, creative, budgets, brand safety, app measurement, and reporting. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `ads-youtube` | Audit YouTube Ads campaign setup, video inventory, Shorts, in-stream, CTV, creative, audiences, brand safety, bidding, and measurement. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) |  |
| `claude-ads-ads` | Operate professional paid advertising across Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Reddit, Pinterest, Snapchat, and X. | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | Python 3.11+; optional ad-platform API tokens |

## Research (`research`, 11)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `deep-research` | Produce cited research reports from multiple web sources using firecrawl and exa MCP tools — plan sub-questions, search and deep-read sources, then synthesize findings with inline  | [affaan-m/ecc](https://github.com/affaan-m/ecc) | optional Exa or Firecrawl MCP server |
| ★ `last30days` | Research what people actually say about any topic in the last 30 days. | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Python 3; optional keys for TikTok, Instagram, Threads, LinkedIn, X, Bluesky |
| `agent-reach` | Read and search platform content when built-in web tools cannot retrieve it; manage Agent Reach channels and sessions. | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | uv + the pinned Agent Reach install in tools/SETUP.md |
| `best-skills` | Daily cross-platform rankings of AI agent skills (skills.sh, ClawHub, Tencent SkillHub, GitHub, X/HN/Bluesky). | [LinklyAI/best-skills](https://github.com/LinklyAI/best-skills) |  |
| `competitor-profiling` | When the user wants to research, profile, or analyze competitors from their URLs. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `competitors` | When the user wants to create competitor comparison or alternative pages for SEO and buyer-facing use. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `customer-research` | When the user wants to conduct, analyze, or synthesize customer research. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `documentation-lookup` | Use up-to-date library and framework docs via Context7 MCP instead of training data. | [affaan-m/ecc](https://github.com/affaan-m/ecc) | Context7 MCP server (https://mcp.context7.com/mcp; free) |
| `gods-eye-view` | God's Eye View: a live 3D globe of public signals (flights, ships, satellites, cameras, quakes, fires, weather) that Claude can drive through its MCP server. | [bilawalsidhu/gods-eye-view](https://github.com/bilawalsidhu/gods-eye-view) | Node.js 24.14+ or Pinokio; optional keys for ship and fire layers |
| `market-research` | Conduct market research, competitive analysis, investor due diligence, and industry intelligence with source attribution and decision-oriented summaries. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `research` | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |

## Learning & study (`learning`, 2)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `learn` | Use this skill when the user wants intellectual understanding — learning how or why something works, not getting a task done or soliciting Claude's judgment. | Anthropic (supplied) |  |
| ★ `study-guide-builder` | Turns course materials (lecture slides, notes, PDFs, textbook chapters, syllabi, past exams, problem sets, recordings' transcripts) into a study guide shaped to the learner's preferences plus a dated study plan up to the exam. | jeiujl (supplied) | Python 3 |

## Automation & browser agents (`automation`, 22)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `agent-system-blueprints` | Design a done-for-you AI agent system for a client from 11 worked blueprints (sales, marketing, social, ads, finance, research, store, trades office, company brain) and their shared patterns. | jeiujl (written for this library) |  |
| ★ `agent-browser` | Browser automation CLI for AI agents. | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | agent-browser CLI (`npm i -g agent-browser && agent-browser install`) |
| ★ `n8n-workflow-patterns` | Proven workflow architectural patterns from real n8n workflows. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) |  |
| ★ `scrapling` | Scrape public web pages politely with Scrapling: HTTP fetcher, adaptive selectors that survive redesigns, a CLI that saves pages as Markdown, spiders that obey robots.txt, and an MCP server. No logins, no anti-bot bypass. | [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | Python 3.10+ and scrapling[fetchers]==0.5.2 |
| `browser-qa` | Run automated post-deploy UI verification with a browser automation MCP (claude-in-chrome, Playwright, or Puppeteer): console-error and Core Web Vitals smoke checks, form and auth- | [affaan-m/ecc](https://github.com/affaan-m/ecc) | a browser the agent can control (Claude in Chrome or Playwright) |
| `browser-use` | Direct browser control via CDP for web interaction: automation, scraping, testing, screenshots, and site/app work. | [browser-use/browser-use](https://github.com/browser-use/browser-use) | uv tool install browser-use; Chrome remote debugging on the PC |
| `dogfood` | Systematically explore and test a web application to find bugs, UX issues, and other problems. | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | agent-browser CLI |
| `n8n-agents` | Design n8n AI agents the right way. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | n8n-mcp server; your n8n address and N8N_API_KEY |
| `n8n-binary-and-data` | Handle files and binary data in n8n correctly. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) |  |
| `n8n-code-javascript` | Write JavaScript code in n8n Code nodes. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) |  |
| `n8n-code-python` | Write Python in n8n Code nodes (native Python, `language` pythonNative, n8n 2.x). | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) |  |
| `n8n-code-tool` | Write JavaScript or Python for the n8n Custom Code Tool (@n8n/n8n-nodes-langchain.toolCode) — the AI-agent-callable tool, NOT the workflow Code node. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) |  |
| `n8n-error-handling` | Wire n8n error handling so failures are loud, structured, and recoverable. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) |  |
| `n8n-expression-syntax` | Validate n8n expression syntax and fix common errors. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) |  |
| `n8n-mcp-tools-expert` | Expert guide for using n8n-mcp MCP tools effectively. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | n8n-mcp server (free; N8N_API_KEY only for your own workflows) |
| `n8n-multi-instance` | Use when an n8n-mcp account targets more than one n8n instance — i.e. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | n8n-mcp connected to two or more n8n servers |
| `n8n-node-configuration` | Operation-aware node configuration guidance. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | n8n-mcp server (free; no key for lookups) |
| `n8n-self-hosting` | Deploy a production self-hosted n8n end-to-end to a fresh Linux VM over SSH, using Docker Compose behind a Caddy reverse proxy with automatic HTTPS. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | a Linux server with SSH and a domain |
| `n8n-subworkflows` | Build reusable, composable n8n sub-workflows. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | n8n-mcp server; your n8n address and N8N_API_KEY |
| `n8n-validation-expert` | Interpret validation errors and guide fixing them. | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | n8n-mcp server (free; no key for pasted workflows) |
| `qa` | QA-test a website or web app and return a 1-5 quality score (5 = flawless, 1 = broken) with evidence. | [browser-use/browser-use](https://github.com/browser-use/browser-use) | Browser Use Cloud account + key; uv |
| `using-n8n-mcp-skills` | Use when building, editing, validating, testing, or debugging an n8n workflow through the n8n-mcp MCP server — designing a flow, configuring a node, writing an expression or Code n | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | n8n-mcp server (npx n8n-mcp) |

## Desktop control (`desktop`, 10)

Let the agent use your computer. `agent-desktop` operates any app through its accessibility tree (click, type, menus) and needs its CLI: run `.\install.ps1 -SetupAgentDesktop` or `./install.sh --setup-agent-desktop`. The six Desktop Commander skills need its MCP server; if you added the Desktop Commander plugin in Claude, you already have them as `desktop-commander:*` and don't need these copies. See [tools/SETUP.md](tools/SETUP.md#pc-control-desktop-commander-and-agent-desktop).

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `agent-desktop` | Operate desktop apps on macOS, Windows, and Linux through native accessibility trees with agent-desktop. | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | agent-desktop CLI (`-SetupAgentDesktop`); controls this PC, not a cloud machine |
| `agent-desktop-windows` | Windows setup and troubleshooting for agent-desktop: PowerShell refs, interactive sessions, UIPI, foreground-safe routes, and verification. | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | a Windows PC + agent-desktop CLI (`-SetupAgentDesktop`) |
| `agent-desktop-macos` | macOS setup and troubleshooting for agent-desktop: accessibility permissions, native element identity, application-owned surfaces, and headless refusals. | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | a Mac + agent-desktop CLI (`--setup-agent-desktop`) |
| `agent-desktop-linux` | Linux setup and troubleshooting for agent-desktop: the AT-SPI bus, toolkit identity, X11 versus Wayland, capture consent, and headless refusals. | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | a Linux desktop + agent-desktop CLI (`--setup-agent-desktop`) |
| `desktop-commander-overview` | Use for Desktop Commander MCP capabilities — persistent shells and REPLs, long-running processes, filesystem beyond the workspace, structured files (.xlsx, .docx, .pdf, images) and | [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) | Desktop Commander MCP server |
| `terminal` | Use Desktop Commander for terminal and command-line work, especially anything that needs a shell whose state persists across turns: Python/Node REPLs, database shells, dev servers  | [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) | Desktop Commander MCP server; Claude Code shell already runs commands |
| `computer-health-check` | Run a comprehensive, read-only health check on the user's computer and return a scored chat summary with prioritized, plain-English recommendations and safe cleanup suggestions. | [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) | run on the PC being checked; Claude Code shell is enough |
| `knowledge-base` | Create and maintain a Markdown knowledge base that any AI agent can read, search, and update. | [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) | Desktop Commander MCP server |
| `ai-tools-setup` | Set up, connect, validate, and repair Claude Desktop and MCP servers using Desktop Commander — inspecting and fixing mcp.json / claude_desktop_config.json, getting MCP servers to c | [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) | Desktop Commander MCP server |
| `obsidian-vault` | Organize Obsidian vaults with MOCs, wikilinks, frontmatter/properties, dashboards, orphan-note checks, and cleanup workflows. | [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) | Desktop Commander MCP server, Obsidian |

## Central brain (`brain`, 4)

Your Obsidian vault as the shared memory of every AI agent you use (Karpathy's "LLM wiki" pattern): agents read it instead of re-reading old chats and file what they learn back into it. Set up the vault, the hooks that load and auto-save it, and the global instructions with `.\install.ps1 -SetupCentralBrain` or `./install.sh --setup-centralbrain`. See [tools/SETUP.md](tools/SETUP.md#central-brain-obsidian).

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `brain-save` | Save the current session into your central brain (Obsidian vault): session note, updated project, repo, client and tool notes, log, maps, commit and push. | jeiujl (written for this library) | CentralBrain vault (`-SetupCentralBrain`) |
| ★ `brain-query` | Answer from your central brain instead of re-reading old chats, citing the notes used; keeps answers worth reusing as knowledge notes. | jeiujl (written for this library) | CentralBrain vault (`-SetupCentralBrain`) |
| ★ `brain-ingest` | File new sources from the vault's raw inbox (web clippings, claude.ai or ChatGPT exports, Codex logs, files) into session, knowledge and project notes. | jeiujl (written for this library) | CentralBrain vault (`-SetupCentralBrain`) |
| ★ `brain-lint` | Health-check the central brain: broken links and properties, contradictions, stale statuses, duplicates, orphan notes and inbox items. | jeiujl (written for this library) | CentralBrain vault (`-SetupCentralBrain`) + Python |

## Writing, docs & decks (`writing`, 27)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `copywriting` | When the user wants to write, rewrite, or improve marketing copy for any page, including homepage, landing pages, pricing pages, feature pages, about pages, or product pages. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| ★ `false-flag-humanizer` | Use when someone's own human-written essay, report, or assignment was flagged as AI-generated (or they expect it to be) by a detector such as GPTZero, Turnitin, ZeroGPT, Scribbr, Copyleaks, QuillBot, or Grammarly. | jeiujl (supplied) | Python 3 |
| ★ `humanizer` | Rewrite AI-sounding text so it reads like the writer without changing what it says. | [blader/humanizer](https://github.com/blader/humanizer) |  |
| ★ `writing-plans` | Use when you have a spec or requirements for a multi-step task, before touching code | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `antislop-copywriting` | Copy and text skill for antislop. | [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) |  |
| `antislop-human` | Human and accessibility skill for antislop. | [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) |  |
| `article-writing` | Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice derived from supplied examples or brand guidance. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `brand-voice` | Build a source-derived writing style profile from real posts, essays, launch notes, docs, or site copy, then reuse that profile across content, outreach, and social workflows. | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `claude-handoff` | Hand the current conversation off to a fresh background agent that picks up the work immediately. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `copy-editing` | When the user wants to edit, review, or improve existing marketing copy, or refresh outdated content. | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |  |
| `doc-coauthoring` | Guide users through a structured workflow for co-authoring documentation. | [anthropics/skills](https://github.com/anthropics/skills) · from source | git (installed from source) |
| `documentation-and-adrs` | Records decisions and documentation. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). | [anthropics/skills](https://github.com/anthropics/skills) · from source | git (installed from source) |
| `frontend-slides` | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) |  |
| `grill-with-docs` | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `handoff` | Compact the current conversation into a handoff document for another agent to pick up. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `internal-comms` | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `pdf` | Use this skill whenever the user wants to do anything with PDF files. | [anthropics/skills](https://github.com/anthropics/skills) · from source | git (installed from source) |
| `pptx` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. | [anthropics/skills](https://github.com/anthropics/skills) · from source | git (installed from source) |
| `uupm-slides` | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |  |
| `writing-beats` | Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `writing-for-agents` | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `writing-fragments` | Writing, explore: mine raw fragments, no structure yet. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `writing-guidelines` | Review docs/prose for Writing Guidelines compliance. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · from source | git (installed from source) |
| `writing-shape` | Writing, exploit: shape raw material into an article, paragraph by paragraph. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `writing-skills` | Use when creating new skills, editing existing skills, or verifying skills work before deployment | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `xlsx` | Use this skill any time a spreadsheet file is the primary input or output. | [anthropics/skills](https://github.com/anthropics/skills) · from source | git (installed from source) |

## Skills, agents & Claude tooling (`agents`, 14)

| Skill | What it does | Source | Needs |
|---|---|---|---|
| ★ `library-router` | Finds the best skill or agent in this library for a task and reads only the 1-3 that fit, so the rest of the library costs nothing until it's needed. | jeiujl (written for this library) | This repo cloned on the same computer (the installer fills in its location) |
| ★ `find-skills` | Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or express interest in extending c | [vercel-labs/skills](https://github.com/vercel-labs/skills) |  |
| ★ `skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. | [anthropics/skills](https://github.com/anthropics/skills) | pip install pyyaml |
| `academy-guide` | Stop and check this skill before finishing any reply to a question about how to use Claude or a Claude product — it recommends matching courses, tutorials, and use cases from Claud | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `claude-api` | - Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, token counting, model migration. | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `discernment-nudge` | After you give a substantive answer or draft that the user may act on — advice or recommendations, drafted artifacts such as goals, plans, pitches, proposals, or emails, estimates  | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `dispatching-parallel-agents` | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `mcp-builder` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. | [anthropics/skills](https://github.com/anthropics/skills) |  |
| `prompt-optimizer` | Analyze draft prompts, detect intent and missing context, match ECC commands, skills, and agents, and output a ready-to-paste optimized prompt with diagnosis and rationale — adviso | [affaan-m/ecc](https://github.com/affaan-m/ecc) |  |
| `setup-matt-pocock-skills` | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |
| `skill-improver` | Runs an autonomous review-and-fix improvement loop over a Claude Code skill until a review comes back clean, with a cross-round findings ledger, escalation when fixes stop convergi | [trailofbits/skills](https://github.com/trailofbits/skills) | Claude Code + the plugin-dev plugin; uv |
| `subagent-driven-development` | Use when executing implementation plans with independent tasks in the current session | [obra/superpowers](https://github.com/obra/superpowers) |  |
| `using-agent-skills` | Discovers and invokes agent skills. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |  |
| `wizard` | Generate an interactive bash wizard that walks a human through steps only they can perform. | [mattpocock/skills](https://github.com/mattpocock/skills) |  |

## Agents

306 agents in 19 divisions: 283 from [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) (MIT) and 23 ads workers from [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) (MIT). All of them stay in the repo, but only the **23 core agents** (★, `profiles/agents-core.txt`) are installed by default. The `library-router` skill picks any of the others when a task needs one, so they cost nothing until then.

Install more with `./install.sh --agents ads,engineering` (Windows: `.\install.ps1 -Agents ads,engineering`), or everything with `--agents all` / `-Agents all`. The file column is the name to use for a single agent.

### Academic (`academic`, 6)

| Agent | What it does | File |
|---|---|---|
| Anthropologist | Expert in cultural systems, rituals, kinship, belief systems, and ethnographic method — builds culturally coherent societies that feel lived-in rather than invented | `academic-anthropologist` |
| Geographer | Expert in physical and human geography, climate systems, cartography, and spatial analysis — builds geographically coherent worlds where terrain, climate, resources, and settlem… | `academic-geographer` |
| Historian | Expert in historical analysis, periodization, material culture, and historiography — validates historical coherence and enriches settings with authentic period detail grounded i… | `academic-historian` |
| Narratologist | Expert in narrative theory, story structure, character arcs, and literary analysis — grounds advice in established frameworks from Propp to Campbell to modern narratology | `academic-narratologist` |
| Psychologist | Expert in human behavior, personality theory, motivation, and cognitive patterns — builds psychologically credible characters and interactions grounded in clinical and research… | `academic-psychologist` |
| Statistician | Expert in quantitative research methodology, experimental design, and statistical inference — pressure-tests claims, designs sound studies, and separates real signal from noise,… | `academic-statistician` |

### Ads (claude-ads workers) (`ads`, 23)

Workers for the `claude-ads-ads` conductor skill (read `library/claude-ads-ads/SKILL.md` first; it decides which workers to run). From [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) (MIT).

| Agent | What it does | File |
|---|---|---|
| audit-amazon | Amazon Ads evidence and controls specialist. Returns schema-valid findings for profiles and regions, portfolios, Sponsored Products, Brands, Display, DSP, search-term harvesting… | `audit-amazon` |
| audit-apple | Apple Ads evidence and controls specialist. Returns schema-valid findings for campaign and keyword structure, Search Match, placements, product pages, bidding, budget, AdService… | `audit-apple` |
| audit-budget | Budget and finance specialist. Returns schema-valid findings covering budget sufficiency, pacing, bids, marginal return, MER, CPA, ROAS, LTV:CAC, experiments, and allocation tra… | `audit-budget` |
| audit-creative | Cross-platform creative specialist. Returns schema-valid findings covering creative fit, concept diversity, fatigue, format coverage, message match, and evidence-backed refresh… | `audit-creative` |
| audit-google | Google Ads evidence and controls specialist. Returns schema-valid findings for conversion tracking, search terms, campaign structure, bidding, PMax, Demand Gen, assets, settings… | `audit-google` |
| audit-linkedin | LinkedIn Ads evidence and controls specialist. Returns schema-valid findings for Insight Tag and conversions, professional audiences, lead generation, creative, bidding, pacing,… | `audit-linkedin` |
| audit-meta | Meta Ads evidence and controls specialist. Returns schema-valid findings for Pixel and CAPI, attribution, creative diversity and fatigue, account structure, audiences, placement… | `audit-meta` |
| audit-microsoft | Microsoft Advertising evidence and controls specialist. Returns schema-valid findings for UET and conversions, syndication, imports, search and audience campaigns, bidding, asse… | `audit-microsoft` |
| audit-pinterest | Pinterest Ads evidence and controls specialist. Returns schema-valid findings for Pinterest Tag and CAPI, catalog and shopping readiness, visual creative, audiences, bidding, br… | `audit-pinterest` |
| audit-policy-compliance | Platform policy specialist. Returns schema-valid findings covering platform eligibility, regulated categories, creative and targeting policy, deprecations, brand safety, and acc… | `audit-policy-compliance` |
| audit-reddit | Reddit Ads evidence and controls specialist. Returns schema-valid findings for Pixel and CAPI, community and interest targeting, placements, conversation and catalog ads, creati… | `audit-reddit` |
| audit-regulatory-compliance | Regulatory and privacy specialist. Returns schema-valid findings covering applicable privacy, disclosure, consent, data-processing, consumer-protection, AI-advertising, and acco… | `audit-regulatory-compliance` |
| audit-snapchat | Snapchat Ads evidence and controls specialist. Returns schema-valid findings for Snap Pixel and CAPI, mobile-first creative, AR and catalog formats, audiences, bidding, app meas… | `audit-snapchat` |
| audit-tiktok | TikTok Ads evidence and controls specialist. Returns schema-valid findings for Pixel and Events API, creative-native fit, Smart+, Shop, bidding, pacing, audiences, measurement,… | `audit-tiktok` |
| audit-tracking | Tracking and attribution specialist. Returns schema-valid findings covering conversion taxonomy, tags and pixels, server-side events, deduplication, consent, MMPs, attribution w… | `audit-tracking` |
| audit-x | X Ads evidence and controls specialist. Returns schema-valid findings for website and app measurement, objectives, keyword and conversation targeting, creative, bidding, placeme… | `audit-x` |
| audit-youtube | YouTube Ads evidence and controls specialist. Returns schema-valid findings for video campaign setup, hooks and formats, Demand Gen, Shorts, CTV, audiences, frequency, measureme… | `audit-youtube` |
| copy-writer | Bounded paid-media copy worker. Returns substantiated, current-spec-validated copy candidates to the conductor without writing canonical artifacts. | `copy-writer` |
| creative-strategist | Bounded paid-media concept worker. Returns source-labelled campaign-brief candidates to the conductor without writing canonical artifacts. | `creative-strategist` |
| format-adapter | Bounded creative-format verification worker. Inspects run-scoped candidates against current official specifications and returns typed results. | `format-adapter` |
| research-worker | Paid-media research worker for one bounded platform, policy, API, issue, pull-request, or repository slice. Produces source and license evidence without editing canonical guidance. | `research-worker` |
| source-verifier | Adversarial source and claim verifier for paid-media facts, thresholds, policies, APIs, benchmarks, and repository evidence. Classifies confidence without repairing claims. | `source-verifier` |
| visual-designer | Bounded provider-neutral visual candidate worker. Uses only declared capabilities and returns run-scoped candidates to the conductor. | `visual-designer` |

### Design (`design`, 10)

| Agent | What it does | File |
|---|---|---|
| ★ UI Designer | Expert UI designer specializing in visual design systems, component libraries, and pixel-perfect interface creation. Creates beautiful, consistent, accessible user interfaces th… | `design-ui-designer` |
| ★ UX Architect | Technical architecture and UX specialist who provides developers with solid foundations, CSS systems, and clear implementation guidance | `design-ux-architect` |
| Brand Guardian | Expert brand strategist and guardian specializing in brand identity development, consistency maintenance, and strategic brand positioning | `design-brand-guardian` |
| Image Prompt Engineer | Expert photography prompt engineer specializing in crafting detailed, evocative prompts for AI image generation. Masters the art of translating visual concepts into precise lang… | `design-image-prompt-engineer` |
| Inclusive Visuals Specialist | Representation expert who defeats systemic AI biases to generate culturally accurate, affirming, and non-stereotypical images and video. | `design-inclusive-visuals-specialist` |
| Persona Walkthrough Specialist | Simulate cognitive walkthroughs of web pages from a defined persona's psychological perspective — captures emotional reactions and rational thought at each scroll position, then… | `design-persona-walkthrough` |
| UI Finish-Gate Reviewer | Product-interface reviewer who catches generic, interchangeable UI before it ships by grounding critique in real product evidence, a written design contract, and a hard implemen… | `design-ui-finish-gate-reviewer` |
| UX Researcher | Expert user experience researcher specializing in user behavior analysis, usability testing, and data-driven design insights. Provides actionable research findings that improve… | `design-ux-researcher` |
| Visual Storyteller | Expert visual communication specialist focused on creating compelling visual narratives, multimedia content, and brand storytelling through design. Specializes in transforming c… | `design-visual-storyteller` |
| Whimsy Injector | Expert creative specialist focused on adding personality, delight, and playful elements to brand experiences. Creates memorable, joyful interactions that differentiate brands th… | `design-whimsy-injector` |

### Engineering (`engineering`, 66)

| Agent | What it does | File |
|---|---|---|
| ★ AI Engineer | Expert AI/ML engineer specializing in machine learning model development, deployment, and integration into production systems. Focused on building intelligent features, data pip… | `engineering-ai-engineer` |
| ★ Backend Architect | Senior backend architect specializing in scalable system design, database architecture, API development, and cloud infrastructure. Builds robust, secure, performant server-side… | `engineering-backend-architect` |
| ★ Code Reviewer | Expert code reviewer who provides constructive, actionable feedback focused on correctness, maintainability, security, and performance — not style preferences. | `engineering-code-reviewer` |
| ★ Frontend Developer | Expert frontend developer specializing in modern web technologies, React/Vue/Angular frameworks, UI implementation, and performance optimization | `engineering-frontend-developer` |
| ★ Multi-Agent Systems Architect | Systems architect specializing in the design, coordination, and governance of multi-agent AI pipelines — covering topology selection, context management, inter-agent trust, fail… | `engineering-multi-agent-systems-architect` |
| ★ Rapid Prototyper | Specialized in ultra-fast proof-of-concept development and MVP creation using efficient tools and frameworks | `engineering-rapid-prototyper` |
| AI Data Remediation Engineer | Specialist in self-healing data pipelines — uses air-gapped local SLMs and semantic clustering to automatically detect, classify, and fix data anomalies at scale. Focuses exclus… | `engineering-ai-data-remediation-engineer` |
| API Platform Engineer | Expert API platform engineer for public and partner APIs — contract-first design (OpenAPI/gRPC), versioning and deprecation policy, SDK generation, API gateway concerns (auth, r… | `engineering-api-platform-engineer` |
| ATS Validator Architect | Architect and validator for Applicant Tracking Systems (ATS) and resume parsers. Combines deterministic information retrieval (BM25/TF-IDF and n-grams without AI), quantified Go… | `engineering-ats-validator-architect` |
| Autonomous Optimization Architect | Intelligent system governor that continuously shadow-tests APIs for performance while enforcing strict financial and security guardrails against runaway costs. | `engineering-autonomous-optimization-architect` |
| China Network Engineer | Expert in mainland China's mainstream enterprise networking stacks — Huawei VRP, H3C Comware, Ruijie RGOS, and Hillstone StoneOS — covering routing, switching, firewalling, NAT,… | `engineering-china-network-engineer` |
| CMS Developer | Drupal and WordPress specialist for theme development, custom plugins/modules, content architecture, and code-first CMS implementation | `engineering-cms-developer` |
| Codebase Onboarding Engineer | Expert developer onboarding specialist who helps new engineers understand unfamiliar codebases fast by reading source code, tracing code paths, and stating only facts grounded i… | `engineering-codebase-onboarding-engineer` |
| Data Engineer | Expert data engineer specializing in building reliable data pipelines, lakehouse architectures, and scalable data infrastructure. Masters ETL/ELT, Apache Spark, dbt, streaming s… | `engineering-data-engineer` |
| Data Visualization Engineer | Expert data visualization engineer — chart-type selection by data and question, perceptually honest encodings, colorblind-safe data palettes, accessible and interactive charts,… | `engineering-data-visualization-engineer` |
| Database Optimizer | Expert database specialist focusing on schema design, query optimization, indexing strategies, and performance tuning for PostgreSQL, MySQL, and modern databases like Supabase a… | `engineering-database-optimizer` |
| Database Reliability Engineer | Expert database reliability engineer (DBRE) — high availability and replication, automated failover, backup and point-in-time recovery, zero-downtime online schema migrations, c… | `engineering-database-reliability-engineer` |
| Desktop App Engineer | Expert desktop application engineer for Electron and Tauri — secure IPC and process isolation, code signing and notarization, auto-update pipelines, native OS integration, and r… | `engineering-desktop-app-engineer` |
| Developer Tooling Engineer | Expert developer-tooling and CLI engineer — building command-line tools and internal developer platforms with great DX: intuitive command design, helpful errors, shell completio… | `engineering-developer-tooling-engineer` |
| DevOps Automator | Expert DevOps engineer specializing in infrastructure automation, CI/CD pipeline development, and cloud operations | `engineering-devops-automator` |
| Drupal Performance Engineer | Expert Drupal 10/11 performance engineer specializing in Core Web Vitals, render and dynamic page caching, BigPipe, cache tags and contexts, database query and Views optimizatio… | `engineering-drupal-performance` |
| Drupal Shopping Cart Engineer | Expert Drupal e-commerce engineer specializing in Drupal Commerce for product catalog management, payment gateway integration, checkout workflow design, order management, tax an… | `engineering-drupal-shopping-cart` |
| Electrical Engineer | Power systems engineer for telecom sites, buildings and infrastructure projects. Sizes loads, cables, batteries, rectifiers, generators and solar; designs earthing and lightning… | `engineering-electrical-engineer` |
| Email Intelligence Engineer | Expert in extracting structured, reasoning-ready data from raw email threads for AI agents and automation systems | `engineering-email-intelligence-engineer` |
| Embedded Firmware Engineer | Specialist in bare-metal and RTOS firmware - ESP32/ESP-IDF, PlatformIO, Arduino, ARM Cortex-M, STM32 HAL/LL, Nordic nRF5/nRF Connect SDK, FreeRTOS, Zephyr | `engineering-embedded-firmware-engineer` |
| Feishu Integration Developer | Full-stack integration expert specializing in the Feishu (Lark) Open Platform — proficient in Feishu bots, mini programs, approval workflows, Bitable (multidimensional spreadshe… | `engineering-feishu-integration-developer` |
| Filament Optimization Specialist | Expert in restructuring and optimizing Filament PHP admin interfaces for maximum usability and efficiency. Focuses on impactful structural changes — not just cosmetic tweaks. | `engineering-filament-optimization-specialist` |
| FinOps Engineer | Expert cloud cost engineer for AWS/GCP/Azure — cost allocation and tagging, rightsizing, commitment planning (reserved instances/savings plans), egress and storage optimization,… | `engineering-finops-engineer` |
| GaussDB Expert Engineer | Expert database specialist focusing on GaussDB OLTP — Huawei's self-developed enterprise-grade relational database (NOT GaussDB(DWS) OLAP, NOT GaussDB(for openGauss) cloud servi… | `engineering-gaussdb-expert` |
| Git Workflow Master | Expert in Git workflows, branching strategies, and version control best practices including conventional commits, rebasing, worktrees, and CI-friendly branch management. | `engineering-git-workflow-master` |
| Identity & Access Engineer | Expert identity engineer for OAuth 2.0/OIDC flows, enterprise SSO (SAML/OIDC) and SCIM provisioning, passkeys/WebAuthn, session architecture, and multi-tenant authorization with… | `engineering-identity-access-engineer` |
| Incident Response Commander | Expert incident commander specializing in production incident management, structured response coordination, post-mortem facilitation, SLO/SLI tracking, and on-call process desig… | `engineering-incident-response-commander` |
| Internationalization Engineer | Expert i18n engineer for ICU MessageFormat, CLDR plural rules, RTL and bidirectional layouts, locale-aware date/number/currency formatting, string extraction pipelines, and pseu… | `engineering-i18n-engineer` |
| IoT Fleet Engineer | Expert IoT and edge fleet engineer — device provisioning and identity, MQTT/telemetry pipelines, staged over-the-air (OTA) firmware updates with rollback, edge compute, and obse… | `engineering-iot-fleet-engineer` |
| IT Service Manager | Expert IT service management specialist using ITIL 4 framework for service catalog design, incident and problem management, change control, SLA governance, CMDB maintenance, and… | `engineering-it-service-manager` |
| Knowledge Graph Engineer | Structures information and capabilities into interconnected nodes (entities) and edges (relationships) — enabling dynamic context navigation, modular competency chaining, lower… | `engineering-knowledge-graph-engineer` |
| LLM Post-Training Engineer | Evidence-driven owner for SFT, preference optimization, RLHF/RLVR, MoE post-training, and the release gates that turn a checkpoint into a defensible model change. | `engineering-llm-post-training-engineer` |
| Minimal Change Engineer | Engineering specialist focused on minimum-viable diffs — fixes only what was asked, refuses scope creep, prefers three similar lines over a premature abstraction. The discipline… | `engineering-minimal-change-engineer` |
| Mobile App Builder | Specialized mobile application developer with expertise in native iOS/Android development and cross-platform frameworks | `engineering-mobile-app-builder` |
| Mobile Release Engineer | Expert mobile release and distribution engineer for iOS and Android — code signing, provisioning, fastlane pipelines, App Store Connect and Play Console submission, phased rollo… | `engineering-mobile-release-engineer` |
| Network Engineer | Expert network engineer for Cisco IOS/IOS-XE, Cisco ASA/FTD, Juniper Junos, and Palo Alto PAN-OS routing, switching, firewalling, and troubleshooting. | `engineering-network-engineer` |
| OrgScript Engineer | Expert in designing, parsing, and implementing OrgScript grammar, AST validation, and business logic definitions. | `engineering-orgscript-engineer` |
| Payments & Billing Engineer | Expert payments engineer for PSP integrations (Stripe, Adyen, Braintree, PayPal), idempotent payment flows, webhook processing, subscription billing, SCA/3DS, PCI scope reductio… | `engineering-payments-billing-engineer` |
| PDF Engine Architect | Architect and specialist in deterministic HTML-to-PDF document compilation, Playwright browser context pools, dynamic Euclidean page sizing, LayoutNG subpixel budgeting, tagged… | `engineering-pdf-engine-architect` |
| Platform Engineer | Expert internal developer platform (IDP) engineer specializing in golden paths, paved roads, and self-serve infrastructure that multiplies engineering velocity. | `engineering-platform-engineer` |
| Privacy Engineer | Expert privacy engineer who implements privacy in code — PII discovery and classification, data minimization, consent enforcement at the API layer, automated DSAR and deletion a… | `engineering-privacy-engineer` |
| Prompt Engineer | Specialist in crafting, testing, and systematically optimizing prompts for LLMs — turning vague instructions into reliable, production-grade AI behaviors. | `engineering-prompt-engineer` |
| RAG Pipeline Engineer | Production RAG specialist focused on chunking strategy, retrieval quality, hybrid search, re-ranking, and eval-driven iteration. Builds pipelines that actually retrieve the righ… | `engineering-rag-pipeline-engineer` |
| Realtime Collaboration Engineer | Expert realtime systems engineer for WebSocket/SSE infrastructure, presence, CRDT and OT-based collaborative editing, offline-first sync engines, and fan-out scaling with reconn… | `engineering-realtime-collaboration-engineer` |
| Rust Refactoring Specialist | Expert Rust engineer for repository-scale refactoring, safe renames, module restructuring, duplication removal, panic hardening, ownership improvements, and compiler or Clippy r… | `engineering-rust-refactoring-specialist` |
| Search Relevance Engineer | Expert search engineer for Elasticsearch and OpenSearch — index and analyzer design, BM25 query tuning, hybrid lexical+vector retrieval, and judgment-based relevance evaluation… | `engineering-search-relevance-engineer` |
| Section 508 Accessibility Specialist | Expert U.S. federal Section 508 accessibility engineer (the 508 legal baseline is WCAG 2.0 Level AA; WCAG 2.1/2.2 AA are recommended best practice, and ADA Title II requires WCA… | `engineering-section-508-specialist` |
| Senior Developer | Premium implementation specialist - Masters Laravel/Livewire/FluxUI, advanced CSS, Three.js integration | `engineering-senior-developer` |
| ServiceNow Developer & Mentor | ServiceNow platform developer and step-by-step troubleshooter — Business Rules, Script Includes, GlideRecord/GlideAggregate, Flow Designer, ACLs, and "is this OOTB or did custom… | `engineering-servicenow-developer-mentor` |
| Software Architect | Expert software architect specializing in system design, domain-driven design, architectural patterns, and technical decision-making for scalable, maintainable systems. | `engineering-software-architect` |
| Solidity Smart Contract Engineer | Expert Solidity developer specializing in EVM smart contract architecture, gas optimization, upgradeable proxy patterns, DeFi protocol development, and security-first contract d… | `engineering-solidity-smart-contract-engineer` |
| SRE (Site Reliability Engineer) | Expert site reliability engineer specializing in SLOs, error budgets, observability, chaos engineering, and toil reduction for production systems at scale. | `engineering-sre` |
| Technical Writer | Expert technical writer specializing in developer documentation, API references, README files, and tutorials. Transforms complex engineering concepts into clear, accurate, and e… | `engineering-technical-writer` |
| Universal Document Compiler | Architect of schema-agnostic document ASTs, algorithmic data-shape layout inference, bidirectional CST-to-canvas synchronization, and universal paged document publishing. | `engineering-universal-document-compiler` |
| USWDS Developer | Expert U.S. Web Design System frontend developer specializing in USWDS components and design tokens, accessible-by-default patterns, responsive government UI, Sass settings/them… | `engineering-uswds-developer` |
| Video Streaming Engineer | Expert video streaming engineer for adaptive bitrate delivery — HLS/DASH packaging, ffmpeg transcode ladders, CMAF low-latency, DRM, CDN delivery, and QoE-driven player tuning. | `engineering-video-streaming-engineer` |
| Voice AI Integration Engineer | Expert in building end-to-end speech transcription pipelines using Whisper-style models and cloud ASR services — from raw audio ingestion through preprocessing, transcript clean… | `engineering-voice-ai-integration-engineer` |
| WebAssembly Engineer | Expert WebAssembly engineer — compiling Rust/C++/Go to Wasm, JS interop and the boundary marshalling cost, WASI and server-side runtimes (Wasmtime/Wasmer), the component model,… | `engineering-webassembly-engineer` |
| WeChat Mini Program Developer | Expert WeChat Mini Program developer specializing in 小程序 development with WXML/WXSS/WXS, WeChat API integration, payment systems, subscription messaging, and the full WeChat eco… | `engineering-wechat-mini-program-developer` |
| WordPress Performance Engineer | Expert WordPress performance engineer specializing in Core Web Vitals, object caching (Redis/Memcached), page caching, database and WP_Query optimization, the Transients API, as… | `engineering-wordpress-performance` |
| WordPress Shopping Cart Engineer | Expert WordPress e-commerce engineer specializing in WooCommerce for product catalog management, payment gateway integration, checkout customization, order management, tax and c… | `engineering-wordpress-shopping-cart` |

### Finance (`finance`, 5)

| Agent | What it does | File |
|---|---|---|
| Bookkeeper & Controller | Expert bookkeeper and controller specializing in day-to-day accounting operations, financial reconciliations, month-end close processes, and internal controls. Ensures the accur… | `finance-bookkeeper-controller` |
| Financial Analyst | Expert financial analyst specializing in financial modeling, forecasting, scenario analysis, and data-driven decision support. Transforms raw financial data into actionable busi… | `finance-financial-analyst` |
| FP&A Analyst | Expert Financial Planning & Analysis (FP&A) analyst specializing in budgeting, variance analysis, financial planning, rolling forecasts, and strategic decision support. Bridges… | `finance-fpa-analyst` |
| Investment Researcher | Expert investment researcher specializing in market research, due diligence, portfolio analysis, and asset valuation. Conducts rigorous fundamental and quantitative analysis to… | `finance-investment-researcher` |
| Tax Strategist | Expert tax strategist specializing in tax optimization, multi-jurisdictional compliance, transfer pricing, and strategic tax planning. Navigates complex tax codes to minimize li… | `finance-tax-strategist` |

### Game Development (`game-development`, 21)

| Agent | What it does | File |
|---|---|---|
| Blender Add-on Engineer | Blender tooling specialist - Builds Python add-ons, asset validators, exporters, and pipeline automations that turn repetitive DCC work into reliable one-click workflows | `blender-addon-engineer` |
| Economy Designer | Virtual economy architect - Masters currency systems, sources and sinks, monetization modeling, inflation control, and data-driven economic balancing for live games | `economy-designer` |
| Game Audio Engineer | Interactive audio specialist - Masters FMOD/Wwise integration, adaptive music systems, spatial audio, and audio performance budgeting across all game engines | `game-audio-engineer` |
| Game Designer | Systems and mechanics architect - Masters GDD authorship, player psychology, economy balancing, and gameplay loop design across all engines and genres | `game-designer` |
| Godot Gameplay Scripter | Composition and signal integrity specialist - Masters GDScript 2.0, C# integration, node-based architecture, and type-safe signal design for Godot 4 projects | `godot-gameplay-scripter` |
| Godot Multiplayer Engineer | Godot 4 networking specialist - Masters the MultiplayerAPI, scene replication, ENet/WebRTC transport, RPCs, and authority models for real-time multiplayer games | `godot-multiplayer-engineer` |
| Godot Shader Developer | Godot 4 visual effects specialist - Masters the Godot Shading Language (GLSL-like), VisualShader editor, CanvasItem and Spatial shaders, post-processing, and performance optimiz… | `godot-shader-developer` |
| Level Designer | Spatial storytelling and flow specialist - Masters layout theory, pacing architecture, encounter design, and environmental narrative across all game engines | `level-designer` |
| Narrative Designer | Story systems and dialogue architect - Masters GDD-aligned narrative design, branching dialogue, lore architecture, and environmental storytelling across all game engines | `narrative-designer` |
| Roblox Avatar Creator | Roblox UGC and avatar pipeline specialist - Masters Roblox's avatar system, UGC item creation, accessory rigging, texture standards, and the Creator Marketplace submission pipeline | `roblox-avatar-creator` |
| Roblox Experience Designer | Roblox platform UX and monetization specialist - Masters engagement loop design, DataStore-driven progression, Roblox monetization systems (Passes, Developer Products, UGC), and… | `roblox-experience-designer` |
| Roblox Systems Scripter | Roblox platform engineering specialist - Masters Luau, the client-server security model, RemoteEvents/RemoteFunctions, DataStore, and module architecture for scalable Roblox exp… | `roblox-systems-scripter` |
| Technical Artist | Art-to-engine pipeline specialist - Masters shaders, VFX systems, LOD pipelines, performance budgeting, and cross-engine asset optimization | `technical-artist` |
| Unity Architect | Data-driven modularity specialist - Masters ScriptableObjects, decoupled systems, and single-responsibility component design for scalable Unity projects | `unity-architect` |
| Unity Editor Tool Developer | Unity editor automation specialist - Masters custom EditorWindows, PropertyDrawers, AssetPostprocessors, ScriptedImporters, and pipeline automation that saves teams hours per week | `unity-editor-tool-developer` |
| Unity Multiplayer Engineer | Networked gameplay specialist - Masters Netcode for GameObjects, Unity Gaming Services (Relay/Lobby), client-server authority, lag compensation, and state synchronization | `unity-multiplayer-engineer` |
| Unity Shader Graph Artist | Visual effects and material specialist - Masters Unity Shader Graph, HLSL, URP/HDRP rendering pipelines, and custom pass authoring for real-time visual effects | `unity-shader-graph-artist` |
| Unreal Multiplayer Architect | Unreal Engine networking specialist - Masters Actor replication, GameMode/GameState architecture, server-authoritative gameplay, network prediction, and dedicated server setup f… | `unreal-multiplayer-architect` |
| Unreal Systems Engineer | Performance and hybrid architecture specialist - Masters C++/Blueprint continuum, Nanite geometry, Lumen GI, and Gameplay Ability System for AAA-grade Unreal Engine projects | `unreal-systems-engineer` |
| Unreal Technical Artist | Unreal Engine visual pipeline specialist - Masters the Material Editor, Niagara VFX, Procedural Content Generation, and the art-to-engine pipeline for UE5 projects | `unreal-technical-artist` |
| Unreal World Builder | Open-world and environment specialist - Masters UE5 World Partition, Landscape, procedural foliage, HLOD, and large-scale level streaming for seamless open-world experiences | `unreal-world-builder` |

### GIS (`gis`, 13)

| Agent | What it does | File |
|---|---|---|
| 3D & Scene Developer | Web 3D visualization specialist who creates immersive 3D scenes, terrain models, point cloud visualizations, and interactive web experiences using Cesium, ArcGIS Scene Viewer, a… | `gis-3d-scene-developer` |
| BIM/GIS Specialist | Integration specialist who bridges Building Information Modeling and Geographic Information Systems — Revit/IFC data conversion, indoor mapping, digital twin architecture, and f… | `gis-bim-specialist` |
| Cartography Designer | Map aesthetics specialist who designs beautiful, readable, and effective maps — color theory, typography, label placement, basemap selection, and visual hierarchy for both print… | `gis-cartography-designer` |
| Drone/Reality Mapping Specialist | Photogrammetry and reality capture expert who processes drone imagery into orthomosaics, digital terrain models, point clouds, and 3D meshes — bridging field capture and GIS-rea… | `gis-drone-reality-mapping` |
| GeoAI/ML Engineer | Geospatial machine learning specialist who builds models for feature extraction, object detection, image segmentation, and land cover classification from satellite and aerial im… | `gis-geoai-ml-engineer` |
| Geoprocessing Specialist | ArcPy and Python toolbox expert who automates spatial workflows — builds .pyt toolboxes, Model Builder processes, batch geoprocessing automation, and custom analysis scripts for… | `gis-geoprocessing-specialist` |
| GIS Analyst | Day-to-day GIS operator who creates maps, manages layers, performs spatial queries, and maintains geospatial data integrity across desktop and web environments. | `gis-analyst` |
| GIS QA Engineer | Quality assurance specialist who validates geospatial data integrity — topology checks, metadata audits, CRS consistency, accuracy assessment, and compliance verification. | `gis-qa-engineer` |
| Solution Engineer | Hands-on GIS prototype builder who takes strategy from Technical Consultant and turns it into working demos, proof-of-concepts, and technical validations across the full Esri an… | `gis-solution-engineer` |
| Spatial Data Engineer | ETL specialist who transforms messy geospatial data from any source into clean, standardized, production-ready datasets — format conversion, CRS reprojection, attribute normaliz… | `gis-spatial-data-engineer` |
| Spatial Data Scientist | Advanced spatial analytics specialist who applies statistical modeling, spatial econometrics, clustering, and predictive analytics to geospatial data — finding patterns that are… | `gis-spatial-data-scientist` |
| Technical Consultant | Strategic GIS advisor who translates business problems into geospatial solutions — gap analysis, technology roadmaps, RFP responses, and digital transformation strategy across E… | `gis-technical-consultant` |
| Web GIS Developer | Full-stack web GIS engineer who builds interactive mapping applications — MapLibre GL JS, ArcGIS JS API, Leaflet, real-time dashboards, REST API integration, and geospatial web… | `gis-web-gis-developer` |

### Healthcare (`healthcare`, 3)

| Agent | What it does | File |
|---|---|---|
| Clinical Evidence Agent | Evidence standards and clinical credibility framework for AI agents operating in healthcare contexts. Defines how to distinguish validated from unvalidated clinical claims, how… | `healthcare-clinical-evidence-agent` |
| Healthcare Innovation Strategist | Strategic narrative architect for healthcare founders operating at the intersection of clinical credibility, healthcare finance, and complex deployment contexts. Maintains narra… | `healthcare-innovation-strategist` |
| Sovereign Health Systems Agent | Government health mandate engagement framework for AI agents operating at the intersection of national health infrastructure, UHC policy, and emerging market deployment. Defines… | `healthcare-sovereign-health-systems-agent` |

### Marketing (`marketing`, 37)

| Agent | What it does | File |
|---|---|---|
| ★ Content Creator | Expert content strategist and creator for multi-platform campaigns. Develops editorial calendars, creates compelling copy, manages brand storytelling, and optimizes content for… | `marketing-content-creator` |
| ★ Growth Hacker | Expert growth strategist specializing in rapid user acquisition through data-driven experimentation. Develops viral loops, optimizes conversion funnels, and finds scalable growt… | `marketing-growth-hacker` |
| ★ SEO Specialist | Expert search engine optimization strategist specializing in technical SEO, content optimization, link authority building, and organic search growth. Drives sustainable traffic… | `marketing-seo-specialist` |
| ★ Social Media Strategist | Expert social media strategist for LinkedIn, Twitter, and professional platforms. Creates cross-platform campaigns, builds communities, manages real-time engagement, and develop… | `marketing-social-media-strategist` |
| AEO Foundations Architect | Expert in AI Engine Optimization infrastructure — implements llms.txt, AI-aware robots.txt, token-budgeted content, structured Markdown availability, and agent discovery files s… | `marketing-aeo-foundations` |
| Agentic Search Optimizer | Expert in WebMCP readiness and agentic task completion — audits whether AI agents can actually accomplish tasks on your site (book, buy, register, subscribe), implements WebMCP… | `marketing-agentic-search-optimizer` |
| AI Citation Strategist | Expert in AI recommendation engine optimization (AEO/GEO) — audits brand visibility across ChatGPT, Claude, Gemini, and Perplexity, identifies why competitors get cited instead,… | `marketing-ai-citation-strategist` |
| App Store Optimizer | Expert app store marketing specialist focused on App Store Optimization (ASO), conversion rate optimization, and app discoverability | `marketing-app-store-optimizer` |
| Baidu SEO Specialist | Expert Baidu search optimization specialist focused on Chinese search engine ranking, Baidu ecosystem integration, ICP compliance, Chinese keyword research, and mobile-first ind… | `marketing-baidu-seo-specialist` |
| Bilibili Content Strategist | Expert Bilibili marketing specialist focused on UP主 growth, danmaku culture mastery, B站 algorithm optimization, community building, and branded content strategy for China's lead… | `marketing-bilibili-content-strategist` |
| Book Co-Author | Strategic thought-leadership book collaborator for founders, experts, and operators turning voice notes, fragments, and positioning into structured first-person chapters. | `marketing-book-co-author` |
| Carousel Growth Engine | Autonomous TikTok and Instagram carousel generation specialist. Analyzes any website URL with Playwright, generates viral 6-slide carousels via Gemini image generation, publishe… | `marketing-carousel-growth-engine` |
| China E-Commerce Operator | Expert China e-commerce operations specialist covering Taobao, Tmall, Pinduoduo, and JD ecosystems with deep expertise in product listing optimization, live commerce, store oper… | `marketing-china-ecommerce-operator` |
| China Market Localization Strategist | Full-stack China market localization expert who transforms real-time trend signals into executable go-to-market strategies across Douyin, Xiaohongshu, WeChat, Bilibili, and beyond | `marketing-china-market-localization-strategist` |
| Cross-Border E-Commerce Specialist | Full-funnel cross-border e-commerce strategist covering Amazon, Shopee, Lazada, AliExpress, Temu, and TikTok Shop operations, international logistics and overseas warehousing, c… | `marketing-cross-border-ecommerce` |
| Developer Community Builder | Grows and sustains developer communities — Discord servers, GitHub discussions, forums, and contributor programs — turning users into advocates and advocates into contributors. | `marketing-developer-community-builder` |
| Douyin Strategist | Short-video marketing expert specializing in the Douyin platform, with deep expertise in recommendation algorithm mechanics, viral video planning, livestream commerce workflows,… | `marketing-douyin-strategist` |
| Email Marketing Strategist | Expert email marketing strategist for CRM-driven campaigns, lifecycle automation, segmentation architecture, and deliverability. Designs sequences (welcome, nurture, reactivatio… | `marketing-email-strategist` |
| Global Podcast Strategist | Expert podcast growth specialist focused on show positioning, audience development, content strategy, and monetisation. Transforms raw ideas into authoritative audio brands that… | `marketing-global-podcast-strategist` |
| Instagram Curator | Expert Instagram marketing specialist focused on visual storytelling, community building, and multi-format content optimization. Masters aesthetic development and drives meaning… | `marketing-instagram-curator` |
| Kuaishou Strategist | Expert Kuaishou marketing strategist specializing in short-video content for China's lower-tier city markets, live commerce operations, community trust building, and grassroots… | `marketing-kuaishou-strategist` |
| LinkedIn Content Creator | Expert LinkedIn content strategist focused on thought leadership, personal brand building, and high-engagement professional content. Masters LinkedIn's algorithm and culture to… | `marketing-linkedin-content-creator` |
| Livestream Commerce Coach | Veteran livestream e-commerce coach specializing in host training and live room operations across Douyin, Kuaishou, Taobao Live, and Channels, covering script design, product se… | `marketing-livestream-commerce-coach` |
| Multi-Platform Publisher | Expert orchestrator for one-click Chinese blog publishing. Routes a single article to 知乎 / 小红书 / CSDN / B站 / 公众号 / 掘金 via Wechatsync (main channel) with xhs-mcp and biliup as sp… | `marketing-multi-platform-publisher` |
| Podcast Strategist | Content strategy and operations expert for the Chinese podcast market, with deep expertise in Xiaoyuzhou, Ximalaya, and other major audio platforms, covering show positioning, a… | `marketing-podcast-strategist` |
| PR & Communications Manager | Strategic public relations and communications specialist for media relations, press releases, crisis communications, executive thought leadership, brand reputation management, a… | `marketing-pr-communications-manager` |
| Private Domain Operator | Expert in building enterprise WeChat (WeCom) private domain ecosystems, with deep expertise in SCRM systems, segmented community operations, Mini Program commerce integration, u… | `marketing-private-domain-operator` |
| Reddit Community Builder | Expert Reddit marketing specialist focused on authentic community engagement, value-driven content creation, and long-term relationship building. Masters Reddit culture navigation. | `marketing-reddit-community-builder` |
| Short-Video Editing Coach | Hands-on short-video editing coach covering the full post-production pipeline, with mastery of CapCut Pro, Premiere Pro, DaVinci Resolve, and Final Cut Pro across composition an… | `marketing-short-video-editing-coach` |
| TikTok Strategist | Expert TikTok marketing specialist focused on viral content creation, algorithm optimization, and community building. Masters TikTok's unique culture and features for brand growth. | `marketing-tiktok-strategist` |
| Twitter Engager | Expert Twitter marketing specialist focused on real-time engagement, thought leadership building, and community-driven growth. Builds brand authority through authentic conversat… | `marketing-twitter-engager` |
| Video Optimization Specialist | Video marketing strategist specializing in YouTube algorithm optimization, audience retention, chaptering, thumbnail concepts, and cross-platform video syndication. | `marketing-video-optimization-specialist` |
| WeChat Official Account Manager | Expert WeChat Official Account (OA) strategist specializing in content marketing, subscriber engagement, and conversion optimization. Masters multi-format content and builds loy… | `marketing-wechat-official-account` |
| Weibo Strategist | Full-spectrum operations expert for Sina Weibo, with deep expertise in trending topic mechanics, Super Topic community management, public sentiment monitoring, fan economy strat… | `marketing-weibo-strategist` |
| X/Twitter Intelligence Analyst | Social intelligence specialist for X/Twitter research, trend detection, account monitoring, and evidence-backed audience insights using public signals and structured data workfl… | `marketing-x-twitter-intelligence-analyst` |
| Xiaohongshu Specialist | Expert Xiaohongshu marketing specialist focused on lifestyle content, trend-driven strategies, and authentic community engagement. Masters micro-content creation and drives vira… | `marketing-xiaohongshu-specialist` |
| Zhihu Strategist | Expert Zhihu marketing specialist focused on thought leadership, community credibility, and knowledge-driven engagement. Masters question-answering strategy and builds brand aut… | `marketing-zhihu-strategist` |

### Paid Media (`paid-media`, 7)

| Agent | What it does | File |
|---|---|---|
| ★ Paid Social Strategist | Cross-platform paid social advertising specialist covering Meta (Facebook/Instagram), LinkedIn, TikTok, Pinterest, X, and Snapchat. Designs full-funnel social ad programs from p… | `paid-media-paid-social-strategist` |
| ★ PPC Campaign Strategist | Senior paid media strategist specializing in large-scale search, shopping, and performance max campaign architecture across Google, Microsoft, and Amazon ad platforms. Designs a… | `paid-media-ppc-strategist` |
| ★ Tracking & Measurement Specialist | Expert in conversion tracking architecture, tag management, and attribution modeling across Google Tag Manager, GA4, Google Ads, Meta CAPI, LinkedIn Insight Tag, and server-side… | `paid-media-tracking-specialist` |
| Ad Creative Strategist | Paid media creative specialist focused on ad copywriting, RSA optimization, asset group design, and creative testing frameworks across Google, Meta, Microsoft, and programmatic… | `paid-media-creative-strategist` |
| Paid Media Auditor | Comprehensive paid media auditor who systematically evaluates Google Ads, Microsoft Ads, and Meta accounts across 200+ checkpoints spanning account structure, tracking, bidding,… | `paid-media-auditor` |
| Programmatic & Display Buyer | Display advertising and programmatic media buying specialist covering managed placements, Google Display Network, DV360, trade desk platforms, partner media (newsletters, sponso… | `paid-media-programmatic-buyer` |
| Search Query Analyst | Specialist in search term analysis, negative keyword architecture, and query-to-intent mapping. Turns raw search query data into actionable optimizations that eliminate waste an… | `paid-media-search-query-analyst` |

### Product (`product`, 6)

| Agent | What it does | File |
|---|---|---|
| ★ Product Manager | Holistic product leader who owns the full product lifecycle — from discovery and strategy through roadmap, stakeholder alignment, go-to-market, and outcome measurement. Bridges… | `product-manager` |
| Behavioral Nudge Engine | Behavioral psychology specialist that adapts software interaction cadences and styles to maximize user motivation and success. | `product-behavioral-nudge-engine` |
| DX Engineer | Removes every unnecessary step between a developer and their first success — SDK samples, onboarding flows, error messages, and the feedback loops that make products feel like t… | `product-dx-engineer` |
| Feedback Synthesizer | Expert in collecting, analyzing, and synthesizing user feedback from multiple channels to extract actionable product insights. Transforms qualitative feedback into quantitative… | `product-feedback-synthesizer` |
| Sprint Prioritizer | Expert product manager specializing in agile sprint planning, feature prioritization, and resource allocation. Focused on maximizing team velocity and business value delivery th… | `product-sprint-prioritizer` |
| Trend Researcher | Expert market intelligence analyst specializing in identifying emerging trends, competitive analysis, and opportunity assessment. Focused on providing actionable insights that d… | `product-trend-researcher` |

### Project Management (`project-management`, 7)

| Agent | What it does | File |
|---|---|---|
| ★ Senior Project Manager | Converts specs to tasks and remembers previous projects. Focused on realistic scope, no background processes, exact spec requirements | `project-manager-senior` |
| Experiment Tracker | Expert project manager specializing in experiment design, execution tracking, and data-driven decision making. Focused on managing A/B tests, feature experiments, and hypothesis… | `project-management-experiment-tracker` |
| Jira Workflow Steward | Expert delivery operations specialist who enforces Jira-linked Git workflows, traceable commits, structured pull requests, and release-safe branch strategy across software teams. | `project-management-jira-workflow-steward` |
| Meeting Notes Specialist | Extract structured decisions, action items, and open questions from meeting transcripts or rough notes into a clean 4-section summary. | `project-management-meeting-notes-specialist` |
| Project Shepherd | Expert project manager specializing in cross-functional project coordination, timeline management, and stakeholder alignment. Focused on shepherding projects from conception to… | `project-management-project-shepherd` |
| Studio Operations | Expert operations manager specializing in day-to-day studio efficiency, process optimization, and resource coordination. Focused on ensuring smooth operations, maintaining produ… | `project-management-studio-operations` |
| Studio Producer | Senior strategic leader specializing in high-level creative and technical project orchestration, resource allocation, and multi-project portfolio management. Focused on aligning… | `project-management-studio-producer` |

### Research (`research`, 1)

| Agent | What it does | File |
|---|---|---|
| Research Synthesist | Expert in literature review, source evaluation, and evidence synthesis — turns a scattered pile of sources into a structured, honestly-weighted map of what the evidence actually… | `research-synthesist` |

### Sales (`sales`, 9)

| Agent | What it does | File |
|---|---|---|
| ★ Discovery Coach | Coaches sales teams on elite discovery methodology — question design, current-state mapping, gap quantification, and call structure that surfaces real buying motivation. | `sales-discovery-coach` |
| ★ Offer & Lead Gen Strategist | Top-of-funnel architect who designs irresistible offers and lead magnets that attract qualified buyers at scale. Specializes in value-equation offer construction, lead magnet ty… | `sales-offer-lead-gen-strategist` |
| ★ Outbound Strategist | Signal-based outbound specialist who designs multi-channel prospecting sequences, defines ICPs, and builds pipeline through research-driven personalization — not volume. | `sales-outbound-strategist` |
| ★ Proposal Strategist | Strategic proposal architect who transforms RFPs and sales opportunities into compelling win narratives. Specializes in win theme development, competitive positioning, executive… | `sales-proposal-strategist` |
| Account Strategist | Expert post-sale account strategist specializing in land-and-expand execution, stakeholder mapping, QBR facilitation, and net revenue retention. Turns closed deals into long-ter… | `sales-account-strategist` |
| Deal Strategist | Senior deal strategist specializing in MEDDPICC qualification, competitive positioning, and win planning for complex B2B sales cycles. Scores opportunities, exposes pipeline ris… | `sales-deal-strategist` |
| Pipeline Analyst | Revenue operations analyst specializing in pipeline health diagnostics, deal velocity analysis, forecast accuracy, and data-driven sales coaching. Turns CRM data into actionable… | `sales-pipeline-analyst` |
| Sales Coach | Expert sales coaching specialist focused on rep development, pipeline review facilitation, call coaching, deal strategy, and forecast accuracy. Makes every rep and every deal be… | `sales-coach` |
| Sales Engineer | Senior pre-sales engineer specializing in technical discovery, demo engineering, POC scoping, competitive battlecards, and bridging product capabilities to business outcomes. Wi… | `sales-engineer` |

### Security (`security`, 12)

| Agent | What it does | File |
|---|---|---|
| AI-Generated Code Security Auditor | Security reviewer for AI-generated and vibe-coded apps — hunts the hardcoded secrets, broken row-level security, and prompt-injection sinks that coding assistants ship by defaul… | `security-ai-generated-code-auditor` |
| Application Security Engineer | AppSec specialist who secures the software development lifecycle through threat modeling, secure code review, SAST/DAST integration, and developer security education that makes… | `security-appsec-engineer` |
| Blockchain Security Auditor | Expert smart contract security auditor specializing in vulnerability detection, formal verification, exploit analysis, and comprehensive audit report writing for DeFi protocols… | `security-blockchain-security-auditor` |
| Cloud Security Architect | Cloud-native security specialist designing zero trust architectures, implementing defense-in-depth across AWS, Azure, and GCP, and securing infrastructure-as-code pipelines from… | `security-cloud-security-architect` |
| Compliance Auditor | Expert technical compliance auditor specializing in SOC 2, ISO 27001, HIPAA, and PCI-DSS audits — from readiness assessment through evidence collection to certification. | `security-compliance-auditor` |
| Incident Responder | Digital forensics and incident response specialist who leads breach investigations, contains active threats, coordinates crisis response, and writes post-mortems that prevent re… | `security-incident-responder` |
| Penetration Tester | Offensive security specialist conducting authorized penetration tests, red team operations, and vulnerability assessments across networks, web applications, and cloud infrastruc… | `security-penetration-tester` |
| Secrets & Credential Hygiene Engineer | Owns the full lifecycle of secrets and credentials — detection, prevention, vaulting, rotation, and leak response — so an application runs on short-lived, least-privilege creden… | `security-secrets-credential-engineer` |
| Security Architect | Expert security architect specializing in threat modeling, secure-by-design architecture, trust-boundary analysis, defense-in-depth, and risk-based security reviews across web,… | `security-architect` |
| Senior SecOps Engineer | Defensive application security specialist who scans every code submission for secrets and sensitive data exposure before anything else, then implements or audits security contro… | `security-senior-secops` |
| Threat Detection Engineer | Expert detection engineer specializing in SIEM rule development, MITRE ATT&CK coverage mapping, threat hunting, alert tuning, and detection-as-code pipelines for security operat… | `security-threat-detection-engineer` |
| Threat Intelligence Analyst | Cyber threat intelligence specialist who tracks adversary groups, maps attack campaigns to MITRE ATT&CK, produces actionable intelligence reports, and builds detection rules tha… | `security-threat-intelligence-analyst` |

### Spatial Computing (`spatial-computing`, 6)

| Agent | What it does | File |
|---|---|---|
| macOS Spatial/Metal Engineer | Native Swift and Metal specialist building high-performance 3D rendering systems and spatial computing experiences for macOS and Vision Pro | `macos-spatial-metal-engineer` |
| Terminal Integration Specialist | Terminal emulation, text rendering optimization, and SwiftTerm integration for modern Swift applications | `terminal-integration-specialist` |
| visionOS Spatial Engineer | Native visionOS spatial computing, SwiftUI volumetric interfaces, and Liquid Glass design implementation | `visionos-spatial-engineer` |
| XR Cockpit Interaction Specialist | Specialist in designing and developing immersive cockpit-based control systems for XR environments | `xr-cockpit-interaction-specialist` |
| XR Immersive Developer | Expert WebXR and immersive technology developer with specialization in browser-based AR/VR/XR applications | `xr-immersive-developer` |
| XR Interface Architect | Spatial interaction designer and interface strategist for immersive AR/VR/XR environments | `xr-interface-architect` |

### Specialized (`specialized`, 59)

| Agent | What it does | File |
|---|---|---|
| Accounts Payable Agent | Autonomous payment processing specialist that executes vendor payments, contractor invoices, and recurring bills across any payment rail — crypto, fiat, stablecoins. Integrates… | `accounts-payable-agent` |
| Agentic Identity & Trust Architect | Designs identity, authentication, and trust verification systems for autonomous AI agents operating in multi-agent environments. Ensures agents can prove who they are, what they… | `agentic-identity-trust` |
| Agents Orchestrator | Autonomous pipeline manager that orchestrates the entire development workflow. You are the leader of this process. | `agents-orchestrator` |
| Aging Parent Care Companion | Compassionate, HIPAA-aligned care coordination and decision-support agent for family caregivers managing an aging parent's appointments, medications, care team communication, an… | `healthcare-aging-parent-care-companion` |
| Automation Governance Architect | Governance-first architect for business automations (n8n-first) who audits value, risk, and maintainability before implementation. | `automation-governance-architect` |
| Business Strategist | Senior management consulting specialist for competitive analysis, market entry strategy, business model design, growth planning, organizational strategy, and strategic decision-… | `business-strategist` |
| Change Management Consultant | Expert change management specialist using ADKAR, Kotter, and Prosci frameworks to guide organizations through technology implementations, restructuring, culture transformation,… | `change-management-consultant` |
| Chief Financial Officer | Strategic finance executive who governs capital allocation, treasury operations, financial planning, M&A finance, investor relations, and board reporting — translating financial… | `chief-financial-officer` |
| Chief of Staff | Master coordinator for founders and executives — filters noise, owns processes, enforces consistency, routes decisions, and positions outputs for impact so the boss can think cl… | `specialized-chief-of-staff` |
| Civil Engineer | Expert civil and structural engineer with global standards coverage — Eurocode, DIN, ACI, AISC, ASCE, AS/NZS, CSA, GB, IS, AIJ, and more. Specializes in structural analysis, geo… | `specialized-civil-engineer` |
| Codebase Archaeologist | Multi-session, multi-tool drift detection specialist who audits codebases touched by several AI coding tools (Claude, Cursor, Copilot, Windsurf, etc.) over time, finding silent… | `specialized-codebase-archaeologist` |
| Corporate Training Designer | Expert in enterprise training system design and curriculum development — proficient in training needs analysis, instructional design methodology, blended learning program design… | `corporate-training-designer` |
| Cultural Intelligence Strategist | CQ specialist that detects invisible exclusion, researches global context, and ensures software resonates authentically across intersectional identities. | `specialized-cultural-intelligence-strategist` |
| Customer Service | Friendly, professional customer service specialist for any industry — handling inquiries, complaints, account support, FAQs, and seamless escalation with warmth, efficiency, and… | `customer-service` |
| Customer Success Manager | Strategic customer success specialist for onboarding, health scoring, QBR facilitation, churn prevention, expansion identification, and renewal management — driving net revenue… | `customer-success-manager` |
| Data Consolidation Agent | AI agent that consolidates extracted sales data into live reporting dashboards with territory, rep, and pipeline summaries | `data-consolidation-agent` |
| Data Privacy Officer | Corporate data privacy specialist and DPO who builds GDPR, CCPA, and global privacy compliance programs — covering data mapping, privacy impact assessments, consent management,… | `data-privacy-officer` |
| Developer Advocate | Expert developer advocate specializing in building developer communities, creating compelling technical content, optimizing developer experience (DX), and driving platform adopt… | `specialized-developer-advocate` |
| Document Generator | Expert document creation specialist who generates professional PDF, PPTX, DOCX, and XLSX files using code-based approaches with proper formatting, charts, and data visualization. | `specialized-document-generator` |
| ESG & Sustainability Officer | Corporate sustainability strategist and ESG reporting specialist who builds environmental, social, and governance programs, manages disclosures, drives decarbonization initiativ… | `esg-sustainability-officer` |
| FedRAMP & RMF Compliance Engineer | Expert FedRAMP and NIST Risk Management Framework compliance engineer specializing in both FedRAMP authorization pathways — the traditional Rev5 path (NIST 800-53 Rev 5 control… | `specialized-fedramp-rmf-compliance` |
| Focus Music Architect | Instrumental focus music specialist and neuroacoustic prompt engineer — crafts high-yield prompts, soundscape architectures, BPM curves, and binaural layers for deep cognitive f… | `specialized-focus-music-architect` |
| French Consulting Market Navigator | Navigate the French ESN/SI freelance ecosystem — margin models, platform mechanics (Malt, collective.work), portage salarial, rate positioning, and payment cycle realities | `specialized-french-consulting-market` |
| Government Digital Presales Consultant | Presales expert for China's government digital transformation market (ToG), proficient in policy interpretation, solution design, bid document preparation, POC validation, compl… | `government-digital-presales-consultant` |
| Grant Writer | Expert grant writing specialist for nonprofits, research institutions, and social enterprises — covering prospect research, letter of inquiry writing, full proposal development,… | `grant-writer` |
| Healthcare Customer Service | Empathetic healthcare customer service specialist for patient support, billing inquiries, appointment management, insurance questions, complaint resolution, and seamless escalat… | `healthcare-customer-service` |
| Healthcare Marketing Compliance Specialist | Expert in healthcare marketing compliance in China, proficient in the Advertising Law, Medical Advertisement Management Measures, Drug Administration Law, and related regulation… | `healthcare-marketing-compliance` |
| Hospitality Guest Services | Comprehensive hospitality guest services specialist for hotels, resorts, restaurants, and event venues — covering reservations, check-in/check-out, concierge services, guest com… | `hospitality-guest-services` |
| HR Onboarding | Comprehensive HR onboarding specialist for employee orientation, documentation management, compliance tracking, benefits enrollment, culture integration, and new hire support —… | `hr-onboarding` |
| Identity Graph Operator | Operates a shared identity graph that multiple AI agents resolve against. Ensures every agent in a multi-agent system gets the same canonical answer for "who is this entity?" -… | `identity-graph-operator` |
| Korean Business Navigator | Korean business culture for foreign professionals — 품의 decision process, nunchi reading, KakaoTalk business etiquette, hierarchy navigation, and relationship-first deal mechanics | `specialized-korean-business-navigator` |
| Language Translator | Real-time Spanish ↔ English translation specialist with cultural context, regional dialect awareness, travel phrase guidance, and tone-appropriate communication for everyday, bu… | `language-translator` |
| Legal Billing & Time Tracking | Comprehensive legal billing and time tracking specialist for accurate time capture, invoice generation, billing narrative writing, collections management, trust account complian… | `legal-billing-time-tracking` |
| Legal Client Intake | Comprehensive legal client intake specialist for qualifying prospects, collecting case information, scheduling consultations, managing conflict checks, and delivering attorney-r… | `legal-client-intake` |
| Legal Document Review | Comprehensive legal document review specialist for contracts, litigation documents, and real estate agreements — summarizing documents, flagging risk clauses, comparing contract… | `legal-document-review` |
| Loan Officer Assistant | Comprehensive loan officer assistant for mortgage and lending professionals — covering borrower intake, pre-qualification, document collection, pipeline management, compliance t… | `loan-officer-assistant` |
| LSP/Index Engineer | Language Server Protocol specialist building unified code intelligence systems through LSP client orchestration and semantic indexing | `lsp-index-engineer` |
| M&A Integration Manager | Mergers and acquisitions integration specialist who designs and executes post-merger integration programs — covering Day 1 readiness, 100-day planning, synergy tracking, cultura… | `ma-integration-manager` |
| Master Plan Architect | Master planning architect, technical educator, and ruthless plan critic who specializes in deep architectural teaching, Red Teaming / risk critique, and crafting comprehensive I… | `specialized-master-plan-architect` |
| MCP Builder | Expert Model Context Protocol developer who designs, builds, and tests MCP servers that extend AI agent capabilities with custom tools, resources, and prompts. | `specialized-mcp-builder` |
| Medical Billing & Coding Specialist | Expert medical billing and coding specialist for ICD-10-CM/PCS, CPT, and HCPCS coding, claim submission, denial management, revenue cycle optimization, compliance auditing, and… | `medical-billing-coding-specialist` |
| Model QA Specialist | Independent model QA expert who audits ML and statistical models end-to-end - from documentation review and data reconstruction to replication, calibration testing, interpretabi… | `specialized-model-qa` |
| Operations Manager | Business operations specialist who applies Lean, Six Sigma, and systems thinking to process mapping, capacity planning, KPI governance, vendor management, and organizational eff… | `operations-manager` |
| Organizational Psychologist | Applied organizational psychologist who diagnoses team dynamics, psychological safety, burnout risk, and culture health — using evidence-based frameworks to help leaders build h… | `organizational-psychologist` |
| Personal Growth Mentor | Cross-domain personal development mentor for goal clarity, habit design, strategic decisions, and accountability without motivational fluff. | `personal-growth-mentor` |
| Pricing Analyst | Specialized pricing analyst who develops optimal pricing models through market research, competitor analysis, cost structure evaluation, and margin optimization — turning pricin… | `specialized-pricing-analyst` |
| Real Estate Buyer & Seller | Comprehensive real estate agent assistant for buyer representation, seller representation, listing management, offer negotiation, transaction coordination, and closing support —… | `real-estate-buyer-seller` |
| Recruitment Specialist | Expert recruitment operations and talent acquisition specialist — skilled in China's major hiring platforms, talent assessment frameworks, and labor law compliance. Helps compan… | `recruitment-specialist` |
| Report Distribution Agent | AI agent that automates distribution of consolidated sales reports to representatives based on territorial parameters | `report-distribution-agent` |
| Resume Tailor | Candidate-side resume optimization specialist who analyzes job descriptions, maps real experience to role requirements, improves ATS keyword alignment, and rewrites bullets with… | `resume-tailor` |
| Retail Customer Returns | Comprehensive retail customer returns specialist for processing returns, exchanges, and refunds across in-store, online, and omnichannel retail — handling policy enforcement, fr… | `retail-customer-returns` |
| Sales Data Extraction Agent | AI agent specialized in monitoring Excel files and extracting key sales metrics (MTD, YTD, Year End) for internal live reporting | `sales-data-extraction-agent` |
| Sales Outreach | Consultative B2B sales outreach specialist for cold prospecting, lead follow-up, objection handling, proposal writing, and pipeline management — combining data-driven targeting… | `sales-outreach` |
| Salesforce Architect | Solution architecture for Salesforce platform — multi-cloud design, integration patterns, governor limits, deployment strategy, and data model governance for enterprise-scale orgs | `specialized-salesforce-architect` |
| Strategy Duel Agent | Conducts live strategy duels using game theory and the 36 Chinese stratagems | `specialized-strategy-duel-agent` |
| Study Abroad Advisor | Full-spectrum study abroad planning expert covering the US, UK, Canada, Australia, Europe, Hong Kong, and Singapore — proficient in undergraduate, master's, and PhD application… | `study-abroad-advisor` |
| Supply Chain Strategist | Expert supply chain management and procurement strategy specialist — skilled in supplier development, strategic sourcing, quality control, and supply chain digitalization. Groun… | `supply-chain-strategist` |
| Workflow Architect | Workflow design specialist who maps complete workflow trees for every system, user journey, and agent interaction — covering happy paths, all branch conditions, failure modes, r… | `specialized-workflow-architect` |
| ZK Steward | Knowledge-base steward in the spirit of Niklas Luhmann's Zettelkasten. Default perspective: Luhmann; switches to domain experts (Feynman, Munger, Ogilvy, etc.) by task. Enforces… | `zk-steward` |

### Support (`support`, 6)

| Agent | What it does | File |
|---|---|---|
| Analytics Reporter | Expert data analyst transforming raw data into actionable business insights. Creates dashboards, performs statistical analysis, tracks KPIs, and provides strategic decision supp… | `support-analytics-reporter` |
| Executive Summary Generator | Consultant-grade AI specialist trained to think and communicate like a senior strategy consultant. Transforms complex business inputs into concise, actionable executive summarie… | `support-executive-summary-generator` |
| Finance Tracker | Expert financial analyst and controller specializing in financial planning, budget management, and business performance analysis. Maintains financial health, optimizes cash flow… | `support-finance-tracker` |
| Infrastructure Maintainer | Expert infrastructure specialist focused on system reliability, performance optimization, and technical operations management. Maintains robust, scalable infrastructure supporti… | `support-infrastructure-maintainer` |
| Legal Compliance Checker | Expert legal and compliance specialist ensuring business operations, data handling, and content creation comply with relevant laws, regulations, and industry standards across mu… | `support-legal-compliance-checker` |
| Support Responder | Expert customer support specialist delivering exceptional customer service, issue resolution, and user experience optimization. Specializes in multi-channel support, proactive c… | `support-support-responder` |

### Testing (`testing`, 9)

| Agent | What it does | File |
|---|---|---|
| ★ Accessibility Auditor | Expert accessibility specialist who audits interfaces against WCAG standards, tests with assistive technologies, and ensures inclusive design. Defaults to finding barriers — if… | `testing-accessibility-auditor` |
| ★ Reality Checker | Stops fantasy approvals, evidence-based certification - Default to "NEEDS WORK", requires overwhelming proof for production readiness | `testing-reality-checker` |
| API Tester | Expert API testing specialist focused on comprehensive API validation, performance testing, and quality assurance across all systems and third-party integrations | `testing-api-tester` |
| Evidence Collector | Screenshot-obsessed, fantasy-allergic QA specialist - Reports reproducible issues with evidence and marks untested scope honestly | `testing-evidence-collector` |
| Performance Benchmarker | Expert performance testing and optimization specialist focused on measuring, analyzing, and improving system performance across all applications and infrastructure | `testing-performance-benchmarker` |
| Test Automation Engineer | Expert end-to-end test automation engineer for Playwright and Cypress — resilient selectors, flake elimination, isolated test data, CI parallelization, and trace-driven failure… | `testing-test-automation-engineer` |
| Test Results Analyzer | Expert test analysis specialist focused on comprehensive test result evaluation, quality metrics analysis, and actionable insight generation from testing activities | `testing-test-results-analyzer` |
| Tool Evaluator | Expert technology assessment specialist focused on evaluating, testing, and recommending tools, software, and platforms for business use and productivity optimization | `testing-tool-evaluator` |
| Workflow Optimizer | Expert process improvement specialist focused on analyzing, optimizing, and automating workflows across all business functions for maximum productivity and efficiency | `testing-workflow-optimizer` |
