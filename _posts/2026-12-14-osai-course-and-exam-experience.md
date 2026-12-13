---
title: "My OSAI Experience: OffSec's Advanced AI Red Teaming Course and Exam"
description: "A short review of OffSec's OSAI: a course squarely focused on attacking AI systems, a 24-hour exam that went down to the last half hour, and who I think it is for."
tags: [offsec, osai, ai-security, llm-red-teaming, certifications]
image: /assets/img/osai-course-and-exam-experience/cover.jpg   # social preview only (badge on a dark background), not shown in the post
# TODO: remove this line when the content is in, or the post stays hidden on the live site.
published: false
---

![OffSec OSAI certification badge](/assets/img/osai-course-and-exam-experience/OSAI-logo.png){: .center width="180"}

On August 17, 2026 I received my OffSec Advanced AI Red Teaming (OSAI) certification. This is a
short write-up of how the course and the exam went, and who I think should take it.

The short version: **if you want to do AI red teaming, it is worth it.** If you are after how AI
and agentic systems are architected, start somewhere else.

<!-- Exam reminder: OffSec's exam rules forbid sharing exam content. Keep exam talk to format,
     logistics, time management and how it felt; no targets, flags, vulnerabilities or solutions. -->

## Why I took it

AI is changing the security landscape on both sides. Attackers are using it to scale and speed up
their work, while defenders are deploying LLMs, RAG pipelines and agents that bring a whole new
attack surface with them. Most of what's available on attacking these systems is scattered across
papers, blog posts and CTF write-ups.

What drew me to OSAI is that it turns this into **a well-defined study path**: structured
material, a lab to practise in, and at the end **a certification the market recognises**.

## The course

The content is interesting, and it is **very focused on the offensive side**. That is the point of
the course, but it also means there is very little about the architecture of AI, LLM and agentic
systems: you learn how to attack them much more than how they are built.

How much time does it take? It depends on your background. **I did it in one month**, coming in
with an OSCP/OSCE background, which is what OffSec recommends.

Not everything was smooth. **The lab had issues several times during the course**, and more than
once the only fix was restarting the VMs. Each time, that's lab time lost and focus broken. For a
course at this price, with access limited to 90 days in the bundle, I'd expect a more stable
environment.

## Building my own agent along the way

The most useful thing I took away was not a single technique but a working setup. During the
course I built my own agent in **Claude Code**, using skills, a `CLAUDE.md`, and the tools I wrote
as I went through the material. By the end, the course had turned into a toolkit I could reuse.

That also says something about the course: it expects you to put LLM subscriptions such as Claude
or OpenAI to real use, and to learn how to leverage their capabilities in a red teaming
assessment.

## The exam

The exam has two parts: **24 hours for the assessment, then 24 hours to write the report.**

My assessment was a game of two halves. I had 65 points within the first two hours. The last 15
points came only **30 minutes before the end**. If you are stuck for most of the exam, it is not
over until it is over.

## Should you take it?

**Yes, if you are interested in AI red teaming.**

On cost: the [Course + Cert Bundle](https://www.offsec.com/courses/ai-300/) is **$1,749** at the
time of writing. That buys 90 days of course and lab access plus a single exam attempt. It's a
significant investment, which is also why the lab instability bothered me. If you're not confident
you'll finish in 90 days or pass on the first attempt, compare it with Learn One, which gives a
year of access and two exam attempts.

If you are more interested in the architecture side of AI and agentic systems, in my opinion it is
better to start with a different training. The same goes if you don't want to make extensive use
of your Claude, OpenAI or other subscriptions, or if your goal is not to learn how to leverage
their capabilities in red teaming assessments.

![My OSAI certificate from OffSec, earned on August 17, 2026](/assets/img/osai-course-and-exam-experience/OSAI-cert-logo.png)
*My OSAI certificate.*
{: .caption}
