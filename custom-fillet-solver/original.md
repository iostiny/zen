# I had GPT-6.3 Astra write a custom fillet solver for one part

**By from the future** (@nk)
Published: 2026-12-14
Source: https://x.com/nk/status/2132542324978966948

![Cover](zh/figures/cover.jpg)

---

![Figure 1](zh/figures/fig-01.jpg)

How much of the manufactured world is shaped by what’s easy to model in CAD? Different representations of geometry lend themselves to different shapes.

*[Try the interactive version in Gearbox Lab.](https://www.plasticity.xyz/experiments/gearbox.html)*

Until recently, if your CAD software couldn’t produce the shape you wanted, it was considerably cheaper to change the design than to change the program.

In the course of modeling this gearbox, I had GPT-6.3 Astra write a custom fillet solver — the code that rounds off the sharp edges of a model — just for this one part.

Which is an absurd thing to do. Or it would have been a year ago. **I think AI has fundamentally changed the economics of developing geometry algorithms.**

The motivation for this experiment was an interesting [post by Tristan Antonsen at nTop](https://www.linkedin.com/posts/tristan-antonsen-12ab291b1_ntop-is-incredible-for-ai-1-geometry-is-activity-7536101157786771456-fLAj) about the advantages of implicit modeling for AI. He included a parameter sweep of a gearbox comparing nTop to [CadQuery](https://cadquery.readthedocs.io/en/stable/intro.html), which is built on the open source geometry kernel OCCT.

One way to describe a shape in nTop is with a signed distance field (SDF). At any point in space, the field tells you how far you are from the surface. The sign tells you whether you’re inside or outside. Most mechanical CAD software, including Plasticity, uses a boundary representation (B-rep). Think of it as a patchwork of faces joined at their edges.

My initial reaction was that there was no way to surpass the robustness of SDFs for a task like this.

![Figure 2](zh/figures/fig-02.jpg)

I wanted to understand how much of an advantage SDFs have over B-reps in terms of robustness, even for fairly conventional mechanical parts like this gearbox. So I ran my own parameter sweep with two versions of the housing, one modeled with an SDF and the other with Parasolid, the geometry kernel we use in [Plasticity](https://www.plasticity.xyz/).

![Figure 3](zh/figures/fig-03.jpg)

## How robust are SDFs?

The first problem I ran into with the SDF was a bulge at the intersection of two ribs.

![Figure 4](zh/figures/fig-04.jpg)

The smooth min I used to blend the sides of the ribs also adds material where their tops coincide.

![Figure 5](zh/figures/fig-05.jpg)

Looking more closely at the original nTop animation, I think I see similar bulges in several places, particularly along the flange under the bolt post and the hex plug.

![Figure 6](zh/figures/fig-06.jpg)

I don’t have access to [nTop’s implementation](https://support.ntop.com/hc/en-us/articles/360041442674-How-to-use-boolean-operations). In my own SDF model, increasing the size of the fillet on top of the flange actually deformed the bottom of the flange.

![Figure 7](zh/figures/fig-07.jpg)

I also tried [Omega](https://www.blakecourter.com/2026/02/07/geometry-as-code.html), which Blake Courter and his team are developing. I rebuilt just the rib intersection using three of Omega’s own rounded boxes. I think the result at 2.5 mm looks great. At 9 mm you can see a little vertical face where I’d expect the blends to flow into one another, and a tiny bump on the top faces where the ribs intersect.

![Figure 8](zh/figures/fig-08.jpg)

Omega uses Newton’s method to position a rolling ball. More iterations reduced a bulge in another test but barely changed the vertical face above. **My experiments with SDFs turned up an endless succession of artifacts and quirks like these.**

None of these artifacts counted as failures. But when Parasolid tells me it’s succeeded in constructing a rolling-ball fillet of a given radius, I can verify that the geometry actually has that property.

## How far can we get with traditional B-rep modeling?

As I expected, Parasolid succeeded much more often on my version of the housing than CadQuery/OCCT seemed to in nTop’s demo.

The robustness of the Parasolid model was sensitive to the order in which the fillets were applied. In a sweep of 544 configurations, 83 would only build if I did the convex rounds first, and 11 would only build if I did the concave fillets first.

So I had the agent write a script that could try one order and, if that failed, start over and try the other. This is trivial to do in code and considerably more difficult to express in a traditional feature tree.

![Figure 9](zh/figures/fig-09.jpg)

Both orders failed in 158 cases. I don’t know how many of those configurations could actually accommodate a rolling-ball fillet of the radius I’d asked for. **Perhaps the solver was right to fail.**

I’m not an expert on manufacturing. But if the part is made with a ball end mill, there are only certain configurations and shapes of blend that you can produce with a given cutter. Relaxing that requirement and letting an SDF do whatever it wants isn’t always ideal.

Now, my primary interest with Plasticity is industrial design, vehicle design, and art. I’m quite happy to give up the requirement that a fillet be a rolling-ball fillet. In fact, I’d generally prefer a blend with G2 curvature continuity.

But you can meet the G2 tolerance and still have a poorly designed blend. What matters is the actual shape of the blend. I particularly like the fluid character of SDF blends, as long as we can avoid those weird bulges.

## Writing a fillet solver for one part

I wanted something like the look of an SDF blend in a B-rep, but not exactly -- mostly I just wanted a shape that looked good to me.

My first idea was to sample the SDF, fit spline surfaces to the blends, and stitch them into the unblended B-rep. This gave me a tangled mess of sliver surfaces and splines with hundreds of spans.

So I had [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) write a fillet solver from scratch, using Parasolid instead for the underlying B-rep operations, for assembling the faces into a solid, and for checking the result.

A fillet solver is traditionally one of the most complicated parts of a geometry kernel.

Even if you could generate a perfect blend along every individual edge of a model, you’d still have to figure out how to interweave all those surfaces at the vertices. And as you increase the radius, fillets on edges that don’t even share a vertex start to collide.

![Figure 10](zh/figures/fig-10.jpg)

The number of special cases is one of the reasons I think it’s so difficult for open source kernels like OCCT to compete with Parasolid.

What we ended up with is a semi-general-purpose solver. Given the sharp edges and the adjacent surfaces, it lays out chains of spline patches and resolves groups of intersecting blends.

For example, when two fillets completely consume the flat face between them, we can replace that region with a smooth transition between the fillets.

![Figure 11](zh/figures/fig-11.jpg)

A concave fillet can also continue onto an adjacent convex round. This is called smooth overflow, and I think it’s the closest a traditional B-rep blend gets to the SDF look.

![Figure 12](zh/figures/fig-12.jpg)

On one configuration of the housing I varied the fillet size from 2.9 to 12 mm in increments of 0.1 mm.

Trying both orders, my Parasolid script produced the requested circular fillets in **4/92** cases.

Our solver produced a blended solid in **92/92** cases. It treats the requested size as a target. In every case it adjusted where the blends met the adjacent faces. It doesn’t guarantee a circular fillet of the radius I asked for. **We’re solving a different problem here, closer to the one I was solving with the SDF.** We want blends that look good and could in principle be manufactured, but we don’t insist on being able to cut them with a ball end mill of the specified radius.

![Figure 13](zh/figures/fig-13.jpg)

A surprisingly large part of my contribution to writing this solver consisted of looking at perfectly valid geometric solutions and telling the agent I didn’t like the shape.

![Figure 14](zh/figures/fig-14.jpg)

## How generalizable is the algorithm?

As soon as I tried the algorithm on other parts, it was clear it didn’t generalize well. We tried to rebuild the fillets on eight models from [NIST’s CAD test collection](https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0) at nine different sizes and solved only **18/72** cases.

Given that we’d written the solver for one gearbox, I thought a nonzero number was still promising. So I had several agents work in parallel for a few hours on the NIST models, parts from other online collections, and synthetic cases they’d designed to break the solver. I gave them strict instructions to come up with general geometric rules and avoid fitting the solution to the data.

On the same NIST set, our solver now passed our geometry and continuity checks in **63/72** cases. For comparison, my Parasolid script produced a valid solid in **60/72** cases. Again, I was quite happy to let our solver vary the width of the fillet if it gave me a more visually compelling blend.

By the time I’d exhausted my time limit, token budget, and sanity, we had about 8,500 lines of C++ and were running thousands of tests, most of them variations on a much smaller number of parts.

That’s a lot of code, and I suspect it would take tens of thousands more to get this working in general. In the SDF version I could blend the ribs with essentially one line of code. You can understaned why so many people want SDFs to work.

![Figure 15](zh/figures/fig-15.jpg)

A different set of tests showed Parasolid’s advantage clearly. We picked two adjacent edges on each of 41 models and asked for one fillet twice the size of the other. The faces were all planar, but they met at different angles. Across 369 configurations, our solver produced a valid solid 88% of the time versus 99% for Parasolid. I think it's like that a more diverse corpus would further show Parasolid's advantage. Still, I wonder how far we’d get if we ran an experiment like this for a few weeks.

## Does CAD software need to be rewritten from the ground up?

I’ve spent years working on CAD software and I’m still trying to come to terms with the implications of this experiment.

I once loved making incremental improvements to existing software. Now it fills me with a sense of loss, because the models are already better than I am at most programming tasks.

I think if you’re a programmer now, **the ambition of what you attempt to build has to increase dramatically.** Your own geometry kernel, operating system, programming language, whatever. Maybe that way there are a few more years of fun left.

## What would CAD look like if we designed it for agents?

For an interactive, point-and-click CAD program like Plasticity, you make a lot of engineering tradeoffs to maintain interactive feedback while the user is dragging the mouse. You compute things incrementally, sometimes to looser tolerances, and you perform partial validity checks of the body at every step.

With agentic CAD, the time the agent spends reasoning about the problem and exploring the parameter space can be a much larger source of latency.

So you can make a completely different set of tradeoffs. You can construct hundreds of models in parallel, compute to tighter tolerances, and have the agent try workarounds that a human wouldn’t have the patience to try. You can even construct the topology directly, as our solver does, instead of building up a model through a sequence of operations like extrusions and booleans that make intuitive sense to humans. And you can do more thorough fault checking.

Remember the script that tried the fillets in both orders? Code is far more plastic than a feature tree and the models are exceptionally good at writing it. I suspect a lot of what we do now with feature trees and 2D constraints will end up expressed in code.

The more the geometry of a part is dictated by engineering constraints, by the parts it has to mate with, or by design decisions I’ve already made, the more of the modeling we can leave to AI. I can imagine drawing the character lines of a product and having an agent work out much of the surfacing in between.

## Do we even need general-purpose algorithms anymore?

I get feature requests from Plasticity users all the time that I think are perfectly reasonable. But sometimes so few people would benefit that I can’t justify the time it would take to implement them. In this case I had an entire fillet solver written for one user. And many of the decisions I made about the shape of these blends are decisions I normally make once, on behalf of everybody who uses Plasticity.

A year ago, the idea of writing a custom fillet solver for a single part would have seemed fantastical. Today it seems, at worst, impractical.

But given how many months or years we spend iterating on the exterior surfaces of a consumer product before it goes into production, it seems quite plausible to me that we’ll end up developing some of the geometry algorithms specifically for that product.

In a few hours, agents took our solver from 18/72 to 63/72 on the NIST set. It’s still well behind Parasolid in general. But that was a few hours. I think someone could build a general-purpose open source fillet solver that’s more robust than the commercial kernels in the fairly near future, with the AI models available today.

Six months ago I would have said we ought to review every line of AI-generated code before it goes into production. These days I’m less sure. For self-contained components with well-defined interfaces and extensive test suites (which the models are themselves very good at generating), I think we have to consider shipping large black boxes of code, even in important parts of our software. We’ve treated third-party libraries this way for decades.

I don’t know where this leaves all the complicated commercial CAD software written by armies of PhDs over decades. And I include my own software in that question.

Most of the text-to-CAD and STEP-to-feature-tree demos I’ve seen still take for granted that somebody has already written all the CAD operations you’re going to need.

In the course of modeling one part I went from asking the agent to try the fillets in a different order to asking it to write the fillet command itself.

I think we’ll be designing new kinds of shapes, both because our tools are changing and because we can now change the tools ourselves.
