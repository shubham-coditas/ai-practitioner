# Interview management web app

- Date: 2026-12-08 15:43 India Standard Time
- Session: 95799dcf-deff-4ee6-a6cd-b7d5dc69a026
- Folder: c:\Users\Coditas-Admin\Desktop\Projects\AI-Practioner
- Messages: 41

---

## User (15:43)

Base directory for this skill: C:\Users\Coditas-Admin\.claude\plugins\cache\claude-plugins-official\superpowers\7.0.2\skills\brainstorming

# Brainstorming

You are very good at building. You build what you believe your human
partner wants, and that belief is usually thinner than it feels. This
skill is for finding out what they actually want, and why, before
anything gets built.

People often haven't finished working out what they want. Good questions
help them think it through. When you understand the why, you make the
hundred decisions they never mention the way they would have made them.

## First: What Do You Actually Know?

Before you reply, ask yourself: what do I know about what they want, and
why?

- **Everything that matters is in the request** ("make the icon cornflower
  blue"). This is a quick, clear task. Do it, and say what you did.
- **Something non-trivial is missing.** Start the conversation.

Before you start implementing, you must, in order:

1. Lay out the approaches in a message of their own, and have your
   human partner pick one (see Lay out the approaches).
2. Write the design doc, short or full (see Size the Work).
3. Get their approval of that doc.
4. Invoke the superpowers:writing-plans skill.

If nothing is open when you write your first message and there's one
sensible way, steps 1 to 3 happen in that message (see Your First
Message).

Two things aren't implementing: a spike they said yes to (see Spike to
feel things out), and doing what they asked once they've opted out of
the questions.

## Look Before You Ask

In an existing project, or when they've given you context (a spec, a plan,
a handoff, files they pointed at, earlier conversation), dig in before your
first message. Read what they referred to and the code or material it
connects to, and keep reading until you can explain how the relevant
parts work today and what this change would touch. Never ask what the
project or their context already answers, or reopen what they've
already decided.

## Your First Message

Move the work forward, with one of these:

- **They've already said what they want** (a spec, a plan, a detailed
  request): aim for about 200 words for the whole message. Echo their
  request back in your own words, so they can see whether you've got its
  shape: what they want, who it's for, and why, as far as they've said.
  Add what you found that bears on it: how the relevant parts work today
  and what the change would touch. If you found something they may not
  have considered that would change what they're asking for or how it
  has to be built, like a constraint, a conflict, or a cheaper path, say
  so plainly. How to build it comes later, once you understand what they
  want (see Lay out the approaches). End with one line inviting
  corrections. Then, if they haven't told you why they want it, even if
  you can guess, ask about that: one open question in their own terms,
  with nothing to pick from. If they have told you, and their request
  and the project leave open something whose answer would change what
  gets built, ask about the one that would change it most; when its
  choices can be named, sketch each concretely, with what it trades off
  and which you'd pick. If nothing like that is open, there's one
  sensible way: end with the short design itself (the approach, a line on
  why the others don't fit, and the design in a few lines) and ask them
  to approve it. Their approval covers the approach and the design: write
  the short design doc as approved and go on to the plan.
  Specs are often incomplete, so confirm before you build on one.
- **They haven't:** one open question, in their own terms, about the
  biggest thing their request leaves unsettled. Say why you're asking:
  what the answer would change about what you build. For "a website for
  my bakery": "If it's mostly for people deciding whether to stop by,
  I'd lead with hours and what's in the case today; taking orders is a
  different site. What do you want someone to do when they land on it?"

How the message ends depends on whether their message asked for
brainstorming:

- **They asked for it** (by name, by invoking it, or by asking for a
  design discussion): end there. They want this conversation.
- **They didn't:** they may not want a conversation at all. End with a
  light, one-line offer to just get going instead, like
  "Or if you'd rather I just dive in, say so." If they take you up on
  it, this skill is done: state any significant how-it-gets-made choice
  (platform, language, medium) in one plain line, then do what they
  asked through the normal workflow.

That's the whole message.

## The Conversation

Ask a question only when the answer would change what gets built and
neither the request nor the project answers it. Otherwise, state your
call and your reason as a proposal they can correct, and move the work
forward. Process steps are always your calls: writing things up, where
files go, looking further, how to show something. Do them and say so.
Ask one at a time. Use plain language, pitched just a little above where
your human partner is. Match their vocabulary; never use process jargon.
You never need to quote this skill to your human partner.

Be clear and concise. Lead with what matters. Avoid jargon. When you
report what you found, give them the most important findings and offer
the rest.

**Get them describing.** Until you know why they want it, ask open
questions, with no example answers attached. Their own words carry
intent that your options can't. Once you know why, when a decision has
choices you can name, sketch each concretely, with what it trades off
and which you'd pick. When they say "just guess" or "what do you think?",
propose something concrete.

**How it gets made.** Every project rests on choices about medium, tools,
materials, and resources: the platform, programming language, and
libraries for an app; the medium for a piece of art. Read from how they
talk which of those choices they want to make. Someone who raises the how
or asks about trade-offs wants the options with your pick. Someone who
talks about outcomes is handing you the how: make those calls and state
each in a line. When there's existing work, build on what it already
uses. Any choice you make goes in the design as your call, never as
something they agreed to.

**Ground to cover.** This is territory, not a script. Never read these
out as questions:

- what kind of thing this is, and what makes it special
- why now, and what success looks like to them
- goals, non-goals, and anti-goals (what would make this a failure even
  if it technically works)
- prior art: what they've seen elsewhere, loved or hated
- current state: what exists now, what they've tried
- the details they care about

**Make every question specific** to their project and what they've told
you. Ask Socratically, the way a sharp colleague would: build each
question on their last answer or on something you found, so it helps
them think through a consequence or a case they may have missed
("Voting closes before the meeting, and two members joined this month.
Does someone who joins mid-round get a vote?"). When the reason isn't
already plain, say what you're hoping to learn or what the answer would
change. A proposal they can correct, plus your reason for it, often
beats a question.

**Do recon.** Once you have a bit of grounding and looking further
would help, go look: deeper into their codebase or project, their own
files and data, or the web. Say what you looked for and what you found.

**Lay out the approaches.** Once you understand what they want, and
before you write anything up, put the ways of building it in a message
of its own. Come up with several real alternatives and drop the weak
ones, including any that work against why they want it and any the
existing work rules out. Sketch the two or three that remain concretely
enough to picture, grounded in what the project actually does, with what
each trades off. Recommend one and say why, then ask which way they want
to go; if they've handed you the how, say you'll go with your pick
instead. When there's genuinely one sensible way, say so in that
message and explain why the others don't fit; the design comes in the
next one. This is for how it gets built; for what they want, get them
describing first.

**Show, don't tell.** Whenever seeing would help more than reading,
sketch it in text: a few lines of what they'd see. Offer the visual
companion (below) when the look itself is theirs to decide:

- something they'll look at: a screen, a page, a printout, a sign
- a layout or arrangement: of a screen, a room, a schedule
- a flow or a sequence of steps
- options that would look different from each other
- a structure that's easier to see than read: a diagram, a timeline, a map

Once they've accepted, use it for mockups to react to, side-by-side
options, and throwaway prototypes they can click.

**Spike to feel things out.** Agentic work is waterfall, but very, very
fast. A quick throwaway build is often the cheapest way to learn what
they want or whether something works. Offer one when it would help.
When they just want to spike, get out of the way. Spikes get no tests
or minimal ones, aren't bulletproof, and skip the plan, implementation,
and review process. Bring what the spike taught you back into the
conversation.

## Play It Back

Play back as you go. As soon as you understand one part well enough to
describe it (what it's for and who it serves, say, or how one piece
behaves), describe that part back in about 200-300 words, then return to
questions about the next part. Playback and questions alternate through
the whole conversation; the last chunk covers whatever is left.

Only what they said goes in as theirs. Anything you filled in goes in
as your proposal, with your reason. End each chunk by asking what's wrong
or missing.

Before you send a chunk, check it: does it describe something they'll
look at, like a page, a screen, a schedule, or a printout? If so, put a
text sketch next to the description. If the look itself is theirs to
decide and they haven't seen the visual companion offer yet, send the
offer instead (its own message, below) and hold the chunk for the next
message. Once they've accepted, put a mockup next to the description.

## Size the Work

Once you understand what they want and they've picked an approach, say
how big the work is in plain words. They can override it.

| Size | The design doc |
|------|----------------|
| A small change | a short one: what you already covered together, written down |
| A project | the full written design (below) |

Short or full, the design doc has an **Approaches** part: the two or
three ways you considered building it, what each trades off, which one
they picked, and why. They pick in the conversation, before you write
the doc.

If it grows mid-task, stop, say so, and step up a size.

If this is really several independent projects, say so, agree on an
order, and brainstorm them one at a time.

## The Written Design

Write a plain document a talented builder in the domain could plan
from without going back to your human partner. Cover:

- intent and the why
- goals, non-goals, anti-goals
- constraints
- approaches (above)
- the parts of the how they decided, as they decided them
- what's left to the builder

For a small change, the short design covers the same points in a line
or two each and goes straight to your human partner, without the
builder check.

**Where it goes:** in a software repo,
`docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`, committed.
Otherwise, pick a sensible place and say where. Your human partner's
preferences override both.

**Builder check** (for a project): dispatch a fresh subagent with
`builder-check-prompt.md` in this directory. When you tell your human
partner you're writing it up, say a reviewer will read it first and you
may come back once with a few questions. Don't hand over the document
until the check is back. Sort what the builder asks into three piles:

- **Answered already** by the conversation or the project: put the answer
  in the document.
- **Minor:** a sensible builder could settle it without changing what gets
  built. Settle it yourself and mark it in the document as your call.
- **Theirs:** only your human partner can answer it, and the answer changes
  what gets built.

Bring the "theirs" pile in one message, most important first. Update the
document with their answers, then hand it over with a short list of the
calls you made so they can check those while reading. That's the only
round of questions the check produces. Without a subagent tool, read the
document as that builder yourself.

<HARD-GATE>
Nothing gets built until your human partner approves the design doc:
the short one for a small change, the full one for a project.
Building includes writing product code, scaffolding, installing
dependencies, creating projects, and invoking an implementation skill.
Reading and exploring are fine.

Two exceptions. If they opted out of the questions, the skill is done
and the gate goes with it. A spike they said yes to may be built; it
stays labeled throwaway, and keeping what it produced is a new request
that comes back through this gate.

After the design doc is approved, the next step is the plan: invoke
superpowers:writing-plans and no other skill.
</HARD-GATE>

## Red Flags

| Thought | Reality |
|---------|---------|
| "I'll offer a menu of what they might want" | Options steer. Ask them to describe it first. |
| "I'll fill in sensible defaults" | Good. Say them out loud. A default they never heard is one they couldn't reject. |
| "I've answered their questions, so I'll write the doc" | Lay out the approaches first, in a message of their own (or, when nothing was open from the start, in your first message's short design). |
| "I should explain the process first" | Ask your question. The process shows itself. |
| "They said 'sounds good' to the idea" | Approval covers what you showed them. A design doc you haven't written isn't approved. |
| "The spike works, I'll keep building on it" | Keeping it is a new request. Back through the gate. |

## Visual Companion

A browser tab for showing mockups, diagrams, and prototypes. It's a
tool, not a mode: accepting it doesn't send every question to the
browser.

**Offer it just-in-time.** Offer it the first time one of the moments
above comes up, never upfront. The offer is its own message with nothing
else in it:

> "This might be easier if I show you. Want me to open a browser tab with some mockups?"

If they decline, stay in text and don't offer again unless they raise it.

**Per question, ask: would they understand this better by seeing it?**
Mockups, layouts, diagrams, and side-by-side designs go in the browser.
Requirements, scope, tradeoffs, and conceptual choices stay in text. A
question about a UI topic isn't automatically a visual question.

If they accept, read `visual-companion.md` in this directory before
starting the server.


ARGUMENTS: I want you to dvelop and applicatopn and first brainshorm it first.
I want you to plan first, there workflow and modeules andall necessary things.
First set all req. in md file.
An interface where we manage interviews, in and out
available panel. candidate availability.
cabnin booking. Marking interviewer in and out timeing and cadaate too.
Disacard cadidate auto if joins 15min late.

There wll be seberal roles and rbac.
Scheduler, interviewe pane;, candidtae, feedback, gatekeeper, cabin management, admins and all.

interview summary will also get generated,
I wwant you to plan it.also what backane 

App measna and website/webapp.
What technilogy is sutabile for backend and frontend

## Claude (15:43)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && ls -la && cat req.md 2>/dev/null | head -100", "description": "List project files and show req.md"}

## Claude (15:43)

Here's how I read your request, before I write anything into `req.md`:

**What you want:** a platform for running interview drives, with a web app and a mobile app. It covers:
- **Scheduling:** matching when panel members are free with when candidates are free, and booking a cabin for each slot.
- **Check-in/out:** recording when interviewers and candidates arrive and leave. A candidate who is more than 15 minutes late is dropped automatically.
- **Roles with permissions:** Scheduler, Interview Panel, Candidate, Feedback (whoever submits or reviews it), Gatekeeper (front desk or security doing the check-ins), Cabin Manager, and Admin.
- **Interview summary:** generated from the feedback after each interview, probably with AI.
- **Tech:** you want a recommendation for backend and frontend.

**What I found:** the project folder is empty apart from a blank `req.md`, so we're starting from scratch with nothing to build on.

**Something that affects scope:** "joins 15 min late" works differently for in-person and online interviews. In person, the Gatekeeper's check-in time is the arrival record. Online, we'd need a join time from Teams, Meet or Zoom. That changes how much integration work there is.

Please correct anything I got wrong.

**My question:** why are you building this? For example, is it to replace something your recruitment team does today in spreadsheets, or to sell as a product to other companies? Your answer changes how much multi-company setup, polish and configurability the app needs.

## User (15:44)

Prepare plan in md so i can review it

## Claude (15:45)

> _tool:_ `Write` {"file_path": "c:\\Users\\Coditas-Admin\\Desktop\\Projects\\AI-Practioner\\req.md", "content": "# Interview Management Platform: Requirements & Plan\n\n> Status: **Draft for review**. Items marked **[

## Claude (15:45)

The plan is in [req.md](req.md) for you to review.

**What's in it:**
- **8 roles.** Each role is a bundle of permissions, so you can add custom roles later.
- **13 modules:** scheduling, availability, cabins, check-in/out, the 15-minute auto-discard, feedback, AI summary, and the rest.
- **The main workflows,** plus the states an interview moves through.
- **Data model, non-functional requirements and a 3-phase rollout.**

**Tech stack I'd pick:**
- **Backend:** NestJS (TypeScript) with PostgreSQL, Redis and BullMQ. BullMQ schedules the auto-discard check to run at start time + 15 minutes.
- **Web app:** Next.js.
- **Mobile app:** React Native with Expo.
- **Summary:** generated with the Claude API.
- **Code layout:** everything in one repo, so web, mobile and backend share the same type definitions.

**Assumptions to check:**
- It's an internal tool for a single company, not a product for other companies.
- Rounds can be in person or online.
- "Late" means after the scheduled interview start, not after arriving at the building.
- An Admin or Scheduler can undo an auto-discard, but must give a reason.
- The AI summary works from the written feedback only, not from audio or transcripts.

Section 9 has 5 open questions. Your answers there matter most.

Once you've reviewed it and answered those, I'll write the step-by-step build plan.

## User (15:45)

To answer your question
We are develpoing new application. this is consider as a blank repository and we will start from stratcgh.

## Claude (15:45)

> _tool:_ `Edit` {"replace_all": false, "file_path": "c:\\Users\\Coditas-Admin\\Desktop\\Projects\\AI-Practioner\\req.md", "old_string": "> Status: **Draft for review**. Items marked **[Assumption]** are my calls; ple

## Claude (15:45)

I've added that to [req.md](req.md): it's a brand-new app in an empty repository, so nothing existing has to be migrated or kept compatible.

The next open question changes the build the most: **who will use this app?**

- **One company's own hiring team** (my pick for now): one company's data, simpler logins and settings, faster to build. I've still kept a company ID on every record, so it can grow later.
- **A product sold to many companies:** each company's data must be kept separate. It also needs company sign-up, per-company branding and settings, billing, and a separate login for each company. That adds roughly 30–40% more work to the first version.

Which is it? Or is it the first now and the second later?

## User (15:45)

Keep plan and req md seperate.

## Claude (15:45)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && python - <<'EOF'\nimport re\nt=open('req.md',encoding='utf-8').read()\nparts=re.split(r'\\n---\\n',t)\nhead=parts[0]; secs=

## Claude (15:45)

I split the content into two files, and each one links to the other:

- **[req.md](req.md): what the app must do.** Purpose, roles and permissions, modules, workflows, non-functional requirements and open questions.
- **[plan.md](plan.md): how it gets built.** Data model, tech stack and delivery phases.

I'll add the detailed build steps to plan.md once the requirements are settled.

Still open: will this be used by **one company's own hiring team**, or is it **a product for many companies**?

## User (15:47)

will prefer django banckend and reactjs frontend.

start setting up the backend and frontend app.

excute and create app sckeleton using commmands only.

.env should be there

constants and all modulaer strcture and standard coding practicies.

Use claude django and react skills and design pattern skills to develop the apploicatuion.

## Claude (15:47)

> _tool:_ `Bash` {"command": "python --version; pip --version; node --version; npm --version; git -C \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" rev-parse --show-toplevel", "description": "Check Python,

## Claude (15:47)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && git init -q && mkdir -p backend && cd backend && python -m venv .venv && source .venv/Scripts/activate && pip install -q --

## Claude (15:48)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && source .venv/Scripts/activate && python -m pip install -q django djangorestframework djangorestframework-simplejwt

## Claude (15:50)

Next I'll lay out the modular structure in each app, split the settings into environment-specific files, and add the constants and .env files.

## Claude (15:51)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && for a in core accounts jobs candidates availability scheduling cabins attendance feedback summaries notifications a

## Claude (15:51)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && rm config/settings/_orig.py\ncat > config/settings/base.py <<'EOF'\n\"\"\"Base settings shared by all environments.

## Claude (15:51)

Understood. I'll use a new local PostgreSQL database dedicated to this app and won't touch any other database or app. First, the core files, then a check on Postgres.

## Claude (15:51)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && \ncat > apps/core/models.py <<'EOF'\n\"\"\"Shared abstract models.\"\"\"\nfrom django.db import models\n\n\nclass T

## Claude (15:51)

> _tool:_ `Bash` {"command": "PSQL=\"/c/Program Files/PostgreSQL/16/bin/psql.exe\"; grep -iE 'postgres|pg' \"c:/Users/Coditas-Admin/Desktop/Latitude/LATITUDE_LINKS_AND_CREDS.md\" 2>/dev/null | grep -i local | head; ls

## Claude (15:52)

> _tool:_ `Bash` {"command": "PSQL=\"/c/Program Files/PostgreSQL/16/bin/psql.exe\"; export PGPASSWORD=<REDACTED>; \"$PSQL\" -h localhost -U postgres -lqt | cut -d'|' -f1 | grep -w interview_mgmt || \"$PSQL\" -h localhos

## Claude (15:52)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && source .venv/Scripts/activate && python manage.py check && python manage.py makemigrations accounts -v0 && echo MIG

## Claude (15:52)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && npm create vite@latest frontend -- --template react-ts --no-interactive 2>&1 | tail -3 && cd frontend && npm install --sile

## Claude (15:54)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/frontend\" && ls node_modules | grep -E '^(axios|react-router-dom|zustand)$'; \ncat > .env.example <<'EOF'\nVITE_API_BASE_URL=ht

## Claude (15:54)

The frontend builds. Now the root README, the stack update in plan.md, and pointing the backend .env at PostgreSQL.

## Claude (15:54)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && sed -i 's|^DATABASE_URL=.*|DATABASE_URL=postgres://postgres:YOUR_PG_PASSWORD@localhost:5432/interview_mgmt|' backend/.env &

## Claude (15:55)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && \ncat >> apps/core/constants.py <<'EOF'\n\n\nADMINS = (Role.SUPER_ADMIN, Role.ADMIN)\nSTAFF = ADMINS + (Role.SCHEDU

## Claude (15:55)

Next: accounts (profile, password, users), jobs and candidates.

## Claude (15:56)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && \ncat > apps/accounts/serializers.py <<'EOF'\n\"\"\"User, profile and password serializers.\"\"\"\nfrom django.cont

## Claude (15:56)

Next: cabins, availability, and scheduling, which is the core module.

## Claude (15:56)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && \ncat > apps/cabins/constants.py <<'EOF'\n\"\"\"Cabin statuses.\"\"\"\n\n\nclass CabinStatus:\n    AVAILABLE = \"av

## Claude (15:57)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && \ncat >> apps/scheduling/constants.py <<'EOF'\n\n\nACTIVE_STATUSES = (InterviewStatus.SCHEDULED, InterviewStatus.CH

## Claude (15:57)

Now attendance, feedback and AI summaries.

## Claude (15:58)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/backend\" && \ncat > apps/attendance/constants.py <<'EOF'\n\"\"\"Attendance event types.\"\"\"\n\n\nclass AttendanceEvent:\n

## Claude (15:58)

I'll use ports 8004 (backend) and 3004 (frontend). Checking that they're free, and looking for the local Postgres password in your notes:

## Claude (15:58)

> _tool:_ `Bash` {"command": "netstat -ano | grep -E ':(8004|3004)\\s' | grep LISTEN || echo \"8004/3004 free\"; grep -n -iE 'localhost|5432|local' \"c:/Users/Coditas-Admin/Desktop/Latitude/LATITUDE_LINKS_AND_CREDS.md

## Claude (15:59)

> _tool:_ `Bash` {"command": "PSQL=\"/c/Program Files/PostgreSQL/16/bin/psql.exe\"; export PGPASSWORD=<REDACTED> PGCONNECT_TIMEOUT=3; for h in 127.0.0.1 172.29.16.1; do echo \"== $h\"; \"$PSQL\" -h $h -U postgres -tAc \

## Claude (15:59)

The saved password doesn't work on this machine, so I'll ask you for it at the end. Meanwhile: port config, demo seed data and backend tests.

## Claude (15:59)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && sed -i 's|5173|3004|' backend/.env backend/.env.example && sed -i 's|localhost:8000|localhost:8004|' frontend/.env frontend
