# How to Make Top 1% 3D Animations With Claude + Blender (50+ Free Prompts)

**By Finn** (@finnardley)
Published: 2026-12-07
Source: https://x.com/finnardley/status/2129835160669446371

![Cover](zh/figures/cover.jpg)

---

most people trying to make 3d animations with Claude right now are stuck on flat html / three.js visuals. they worked a month ago, and i was posting them too:

> Embedded post by [@finnardley](https://x.com/finnardley/status/2120993184561995884) (Nov 12, 2026): "WOW, fable 5.2 is fucking insane… this entire video i just made was drawn and animated with full HTML code from fable … heres how claude made this: wrote ONE html file where javascript draws every frame on a canvas; drew the robot, the rust and every rivet in code, no assets; rendered its own frames in a hidden browser, looked at them and fixed what looked cheap; exported every frame and stitched them into a video with ffmpeg."

the problem is 500 accounts are running the exact same flat look now. and if u switch to AI video generators instead, it gets way too expensive once u start automating them and remaking shots to get them usable (plus text warps and clips never get u clean camera movement bursts consistently).

over the last 2 weeks i spent over $2000 in credits putting together a Claude skill + 50 prompt templates that control Blender directly so u can start building real 3d animations locally for Shorts, TikToks, explainers, product promos, or full YouTube videos. look at the 3d styles dominating feeds right now:

![Figure 1](zh/figures/fig-01.jpg)

> (fair warning, this guide is packed. bookmark it now so u dont lose it. whether u make faceless videos, Shorts, TikToks, client edits, or product animations, this saves u months of trying to learn Blender or burning cash on AI video credits)

and if u get something out of it, a like, RT or quote on the post helps a ton. took me weeks to build and hours to write up, takes u 2 seconds.

---

## 7-minute one-time setup

u only wire this up once inside Claude Desktop:

1. download Blender (free) and install the Blender MCP plugin. leave Blender open while u work.
2. grab the **finn-x-blender-mcp.zip** skill file at the end of article (dont unzip it) from the free kit link at the bottom.
3. open Claude -> Plugins -> Add -> Upload Plugin -> drop the zip in.
4. connect an image generator in Claude for the ref stills (any platform works natively, or drop in your own ref image).
5. click Allow the first time Claude asks to control Blender.
6. type **/finn-x-blender-mcp** + 2 sentences describing the 3d shot u want.

```text
/finn-x-blender-mcp 6-second living x-ray shot of a shark using Shark.blend with thin white callout lines
```

![Figure 2](zh/figures/fig-02.jpg)

---

## what u actually get inside the 50 3d templates

the 50 templates cover pretty much every 3d style people actually use across Shorts, TikTok, YouTube, and client edits, and u can swap the subject to literally any product, object, or topic. from stylized Shorts to mechanical cutaways and dark 3d explainers:

![Figure 3](zh/figures/fig-03.jpg)

- **3d explainers & cutaways:** living x-ray shots, exploded views of machines/products over a dark workbench, neural networks, dna helixes, domino chains, miniature rooms
- **business, finance & SaaS:** 3d rising bar charts, stock line graphs, stacked cash, statue price bands, timeline rails, crowd stats, versus comparisons
- **storytelling & visual hooks:** detective case file desks where pages slide open to reveal blueprints, HUD scans, glowing light tables, newspaper headlines, retro tv frames, dark hero objects with white callouts
- **maps, globes & worlds:** tactical war room tables with moving pieces, glowing map route traces, glass globes, terrain flyovers, 3d photo parallax
- **3-second retention widgets & motion graphics:** fingerprint scan, map scan, 6-digit code, phone screen mockups, shattered glass title cards

![Figure 4](zh/figures/fig-04.jpg)

---

## 12 YouTube channels to study for 3d inspo (and what to steal from each)

before u run your first prompt, spend 15 minutes checking how the best 3d channels pace their cuts, frame camera moves, and hook viewers in the first 3 seconds. here's the exact inspo list i use (from 84B-view Shorts giants down to tiny 10-video breakouts):

![Figure 5](zh/figures/fig-05.jpg)

### viral stylized 3d & 2.5d Shorts:

- **[Zelva](https://www.youtube.com/@zelvastudio)** (19 vids, 12.6M views): stylized comic/painterly lighting + dramatic camera angles that stand out instantly from generic 3d.
- **[Ricks Clips](https://www.youtube.com/@ricksclips3000)** (231K subs, 485M views): simple 2d characters placed inside vivid 3d Blender worlds (33M views on a single railroad Short).
- **[Zack D. Films](https://www.youtube.com/@zackdfilms)** (29.9M subs, 84.8B views): study how he starts frame 1 mid-action with zero intro fluff. matches Living X-Ray and Exploded View.

### moody 3d storytelling & long-form pacing:

- **[fern](https://www.youtube.com/@fern-tv)** (5.8M subs, 774M views): gold standard for dark moody lighting and slow 3d camera push-ins. pairs directly with Station Nine, Case File, and Detective HUD.
- **[LEMMiNO](https://www.youtube.com/@LEMMiNO)** (5.9M subs, 688M views): study his minimal white callout lines, archival paper slides, and clean dark maps. matches Light Table and Map Route Trace.
- **[MagnatesMedia](https://www.youtube.com/@MagnatesMedia)** (1.9M subs, 195M views): best reference for business storytelling, newspaper headlines, money stacks, and 3d photo parallax.

### 3d cutaways, science & maps:

- **[Jared Owen](https://www.youtube.com/@JaredOwen)** (4.5M subs, 550M views): cleanest mechanical exploded views and labeled 3d cutaways on YouTube.
- **[neo](https://www.youtube.com/@neoexplains)** (3.0M subs, 418M views): study his glass globes, terrain flyovers, and glowing border/route lines.

### tiny breakout channels under 15 videos (steal the hook angle, not the topic):

- **[Dig Deep 3D](https://www.youtube.com/@digdeep3d)** (11 vids, 17.9M views): "How a [boring thing] becomes a [crazy build]" format.
- **[PivotAndPinion](https://www.youtube.com/@pivotandpinion)** (8 vids, 10.6M views): 3d machine explainers in an underserved language (Tamil).
- **[cove3D](https://www.youtube.com/@cove3d)** (9 vids, 6.1M views): "everyday mistake" 3d explainers people immediately send to their group chat.
- **[BuildUp 3D](https://www.youtube.com/@thebuildup3d)** (10 vids, 2.9M views): historical city and landmark time-lapse builds (Las Vegas Strip, Times Square).

---

## bonus: what else is packed inside finn-x-blender-mcp.zip

instead of making u juggle 5 different downloads, i merged my entire 3d & animation stack directly into **finn-x-blender-mcp.zip** so Claude routes to the right engine automatically from one upload:

- **4K Blender MCP + 50 shot templates:** x-rays, exploded views, globes, 3d charts, maps, UI widgets, plus the full build manual and triage guide.
- **[Ricks Clips](https://www.youtube.com/@ricksclips3000) 2.5D/3D Studio (485M views · ricks-clips-studio/):** full Claude + Three.js + Remotion mini-studio with 20 rigged characters, 1930s downtown & grocery store 3d sets, camera grammar, automated framing checks, and Lite/Full lighting tiers.
- **Roblox 3D Blender & Minecraft 3D Blender workflows:** the exact $0 Claude Code x Blender story animation workflows behind Roblox story channels pulling 400M+ views and brand-new Minecraft 3D Shorts channels hitting 10M+ views on their first 9 uploads.
- **viral full-code animation workflows:** **[Kurzgesagt](https://www.youtube.com/@kurzgesagt)** (4.0B views), **[The Infographics Show](https://www.youtube.com/@TheInfographicsShow)** (7.0B views), Stickman code animations, and Map Explainers, all routed straight inside **/finn-x-blender-mcp**.

---

## get the all-in-one skill + 50 prompts (free)

grab **finn-x-blender-mcp.zip** (everything bundled into one Claude plugin) + the full 50+ prompt library here:

[finnvault-56v.pages.dev/?vault=2](https://finnvault-56v.pages.dev/?vault=2)
