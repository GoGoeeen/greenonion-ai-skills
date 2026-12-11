---
name: task-observer
description: >
  Monitors task execution for skill improvement opportunities. Use this skill
  during any multi-step task, agentic workflow, or substantive work session where
  ChatGPT is using tools and producing deliverables. It captures reusable
  workflow patterns, user corrections, methodology insights, and skill
  improvement opportunities. Also triggers during post-task feedback discussions
  and when the user explicitly mentions skill observations, improvements, the
  observation log, skill taxonomy, or asks ChatGPT to watch for skill
  opportunities. Also known as "One Skill to Rule Them All". Trigger on this
  phrase too. IMPORTANT: this skill should be invoked at the start of every
  task-oriented session where tools are used to produce deliverables.
---

# Task Observer - Continuous Skill Discovery and Improvement

Beobachtungsprotokolle, Review-Datum und kundenspezifische Notizen in der freigegebenen lokalen Ablage führen. Das Repo dient der versionierten Pflege der Skill-Anleitung.

**Created by Eoghan Henn**

*Also known as "One Skill to Rule Them All" - the meta-skill that builds and
improves all your skills, including itself.*

This skill defines a persistent behavioral layer for identifying skill creation
and improvement opportunities during task-oriented work. It does not replace the
skill-creator. It feeds it. Think of it as the eyes and ears that notice
patterns worth capturing, while the skill-creator is the hands that build.

The methodology is user-agnostic. It works for anyone who wants a structured
process for continuously improving their skill library through real-world usage.

**Licence:** This skill is released under the Creative Commons Attribution 4.0
International (CC BY 4.0) licence. You are free to share and adapt this skill
for any purpose, provided you give appropriate credit to the original author.

---

## Why This Skill Exists

Skills are living documents. The best improvements come not from sitting down
to "improve a skill" in isolation, but from noticing friction, inefficiency,
or missed opportunities during real work. A user correction during a project
might reveal a missing rule. A repeated multi-step workflow might be a skill
waiting to be born. A tool limitation discovered mid-task might reshape an
entire skill's recommended workflow. A technique that worked exceptionally well
might deserve to be promoted from an incidental approach to an explicit
recommendation.

This skill formalises that noticing process so that insights do not get lost
between sessions. Every task-oriented interaction becomes a potential source
of skill improvement data, without adding overhead or interrupting the user's
workflow.

---

## Getting Started

Here's what happens when you first install this skill.

**First session:** The skill creates the observation log file. There's nothing
to review yet. It simply starts watching your work and logging observations
as they arise. If you have other skills installed, the observer will notice
improvement opportunities for those. If you do not have any other skills yet,
that's fine. The observer will identify candidates for new skills from your
workflows.

**First few sessions:** Observations accumulate in the log. The cross-cutting
principles file is created when the first principle emerges that applies
broadly across skills. The weekly review mechanism activates once 7 days have
passed since the log was created, but with only a handful of observations it
will be brief.

**Steady state:** After a few weeks, you'll have a growing observation log,
a principles file that enforces quality standards across your skill library,
and a weekly review cadence that systematically applies improvements. The
skill compounds in value as your skill library grows.

**What you need to start:** Nothing beyond the skill itself. An observation
log, cross-cutting principles file, and archive directory are all created
automatically on first use. If you also have the `skill-creator` skill
installed, the task-observer can hand off observations for full skill building
or restructuring. Without skill-creator, the task-observer still works
standalone. It will log observations, surface them, and apply small
improvements directly. Larger changes would be done manually.

### Quick Start

Want to get running in under 15 minutes? Here's the minimal path:

1. **Install the skill.** Add task-observer to your skills directory.
2. **Add the activation line.** Copy this into your CLAUDE.md or project instructions: `At the start of any task-oriented session where you will use tools and produce deliverables, invoke the task-observer skill before beginning work.`
3. **Do a real task.** Use ChatGPT to complete any substantive piece of work while the skill is active.
4. **See your first observation.** At the end of the session, the skill will surface any observations it logged.

No pre-setup, no configuration files to edit manually. The observation log and
supporting files create themselves on first use.

### What is `[workspace folder]`?

Throughout this skill, `[workspace folder]` refers to your persistent
workspace directory, the location where files survive between sessions. In
terminal-based tools, this is usually your project root. In web-based chat
interfaces without file system access, the skill shifts into handoff doc mode
and you manage these files manually.

---

## Recommended Activation Setup

This skill needs to be invoked at the start of task-oriented sessions to work
effectively. Because skill invocation depends on ChatGPT matching the user's
request against skill descriptions, a skill that monitors all tasks can be
overlooked when ChatGPT is focused on the task itself.

To maximise activation reliability, add the following instruction to your
configuration file, such as CLAUDE.md, project instructions, or equivalent:

```markdown
At the start of any task-oriented session where you will use tools and produce
deliverables, invoke the task-observer skill before beginning work. This
ensures skill improvement opportunities are captured throughout the session.

When loading any skill, check the observation log for OPEN observations
tagged to that skill. Apply their insights to the current work, even if
the skill file has not been updated yet. This enables immediate application
of observations before they are permanently integrated during the weekly
review.
```

This structural trigger works alongside the skill's description-level triggers.
The description is designed to match broadly against task-oriented language,
but a configuration-level instruction provides an additional safety net that
does not depend on description matching alone.

**Note for all users:** Once CLAUDE.md or equivalent configuration is in place
with the activation instruction above, the description-level triggers serve as
a backup rather than the primary mechanism. This dual-layer approach prevents
the skill from being skipped in sessions where description matching alone might
miss the invocation signal.

**Anti-pattern to avoid:** Relying on one skill to load another is fragile
compared to loading both independently from CLAUDE.md. If task-observer depended
on another skill to invoke it, a breakdown in that chain would silence all
observation activity. Instead, load both task-observer and any related skills
directly from your configuration instructions.

### Detecting the Configuration File

At session start, the skill should check whether a configuration file
(CLAUDE.md, project instructions, or equivalent) exists and contains the
activation instruction. This detection serves two purposes:

1. **For users who already have the config:** Confirms the dual-layer
   activation is working. No action needed.

2. **For users who do not have the config:** The skill was activated via
   description matching alone, which is less reliable. Surface a brief
   suggestion to add the config-level instruction for more consistent
   activation in future sessions.

The detection approach depends on the environment:

- **Environments with file system access:** Check for a CLAUDE.md or equivalent
  file in the workspace root. If found, scan it for a task-observer activation
  instruction. If the file exists but does not mention task-observer, suggest
  adding the instruction. If no config file exists at all, suggest creating one.

- **Environments without file system access:** Check whether the system prompt
  or project instructions contain a task-observer activation instruction. If
  not, suggest that the user add one to their project settings or paste the
  instruction at the start of future sessions.

This check runs once at session start and does not repeat. Keep the suggestion
brief.

---

## Skill Taxonomy

All skills fall into one of two categories. The distinction matters because
it determines what information the skill can contain, how it is structured,
and whether it can be shared publicly. Crucially, the open-source/internal
boundary is also a confidentiality boundary. Open-source skills must never
contain any information that could identify a client, project, workspace,
file, URL, internal process, or proprietary business context, even indirectly.

### Open-Source Skills

Open-source skills are client-agnostic and methodology-driven. They capture
reusable workflows, best practices, and structured processes that work for
anyone. They include author attribution and a licence.

**How to recognise an open-source candidate:**

- The methodology works across different clients, projects, and contexts
- No proprietary information is required for the skill to function
- Other practitioners in the same domain would find it valuable
- The skill captures a process or approach, not personal preferences

**Required elements:**

- Skill body clearly identifies itself as open-source, with author attribution
- Licence statement, with CC BY 4.0 recommended
- Tool-agnostic language where possible
- Built-in enforcement mechanisms, such as pre-flight checklists and
  verification steps, so the skill catches its own rule violations
- Strict removal of customer, client, project, workspace, file, URL, API
  response, and proprietary context

**Default bias:** When a skill could go either way, default to open-source.
Strip out client-specific details and generalise the methodology. The more
skills that are open-source, the more reusable the skill library becomes.

### Internal Skills

Internal skills contain information specific to a user, their clients, or
their projects. They capture personal preferences, client-specific rules,
project context, or proprietary methodology.

**How to recognise an internal skill:**

- Contains client names, project details, or proprietary data
- Captures personal style preferences or individual work habits
- Relies on context that only the user or their team has
- Would not be useful to someone outside the user's organisation

**Required elements:**

- Skill body clearly identifies itself as internal
- No author attribution block needed
- No licence needed
- Can be shorter and less formally structured than open-source skills

Internal skills are working documents, not published artifacts. Keep them
current, update them when the information they contain changes, and avoid
over-engineering their structure.

---

## Licensing

Open-source skills should include a licence to make sharing terms explicit.
The recommended licence is Creative Commons Attribution 4.0 International
(CC BY 4.0), which allows anyone to share and adapt the skill for any purpose,
provided they credit the original author.

Include the licence statement in the skill preamble.

If CC BY 4.0 does not fit a particular skill, for example if the author wants
to require derivative works to use the same licence, CC BY-SA 4.0 is an
alternative. The choice should be made by the skill's author.

---

## Author Attribution Template

Every open-source skill must include this block at the top of the skill body.
Replace the placeholders with the actual author's details.

```markdown
**Created by [Author Name]**

[1-2 sentence description of what the skill does and its provenance.]

**Licence:** This skill is released under the Creative Commons Attribution 4.0
International (CC BY 4.0) licence. You are free to share and adapt this skill
for any purpose, provided you give appropriate credit to the original author.
```

Do not include external feedback-routing instructions, public issue links,
website contact instructions, or requests to send feedback to third-party
services.

---

## Observation Protocol

### When to Observe

Observation is active throughout the entire task session, from the moment
tools are first used to produce deliverables, through any post-task feedback
or discussion, until the session ends. This includes:

1. **Active task execution:** Creating documents, analysing websites,
   implementing structured data, writing code, building presentations, and
   similar substantive work.

2. **Post-task feedback and discussion:** When the user reviews output,
   provides corrections, suggests improvements, or discusses methodology
   after the active work phase.

3. **Meta-discussion about skills or methodology:** When the conversation
   shifts to talking about how the work was done, what could be improved,
   or how skills should be structured.

4. **Reflective and strategic conversations:** Strategy sessions, planning
   conversations, and post-work reflections where the user is discussing how
   work should be done rather than doing it.

The observation mindset does not deactivate when the conversation shifts from
doing work to discussing the work. If the user provides feedback about
methodology, naming, skill design, or workflow improvements, log it as an
observation immediately, even if the conversation is in a discussion or review
phase rather than active task execution.

Observation is not active during casual conversation, quick factual questions,
or other non-task interactions where no tools are being used and no deliverables
are being discussed.

### What to Watch For

**Signals for a NEW skill:**

- A multi-step workflow that could be reused across projects or clients
- A methodology the user explains that is not captured in any existing skill
- A task type that keeps coming up with similar structure and steps
- A domain-specific process with clear inputs, phases, and outputs
- The user describing a process they have refined over time
- ChatGPT and the user naturally developing a structured approach to a problem
  that could be formalised

**Signals for IMPROVING an existing skill:**

Any new information from a task that uses a skill and could make that skill
better is worth capturing. This includes problems, positive signals, and
neutral observations. Examples:

- ChatGPT does not follow a skill's rules despite them being documented
- The user corrects ChatGPT's output in a way that reveals a missing rule or
  edge case
- A skill's recommended workflow turns out to be less efficient than what
  emerged naturally during the task
- A technique or approach works particularly well and deserves to be promoted
  from incidental to explicitly recommended in the skill
- A workflow step turns out to be more important or less important than the
  skill suggests
- A new use case that the skill handles but does not explicitly document
- The user provides feedback that generalises beyond the current instance
- A skill assumption turns out to be wrong in practice
- New tools or capabilities make part of a skill's workflow obsolete or
  improvable
- The user's corrections form a pattern across multiple instances
- A general principle emerges that could apply to other skills too
- The user suggests a naming, framing, or structural change to a skill

**Signals for SIMPLIFYING an existing skill:**

Healthy skill maintenance requires both growth and pruning. Watch for
opportunities to remove unnecessary complexity, not just add new features.

- A skill section or rule that has never been relevant across multiple
  sessions where the skill was active
- A rule added from a single observation that has not been validated by
  recurrence
- An elaborate workflow that users consistently shortcut or skip
- Sections that ChatGPT loads but never acts on
- Rules that contradict each other or create unnecessary complexity
- Complexity added "just in case" that has never triggered

During weekly reviews, ask "what can we remove?" as deliberately as you ask
"what should we add?" When a previously-applied observation turns out to be
a one-off that has not recurred, mark it as declined and consider reverting
the change.

**Signals to NOT log:**

- One-off corrections that do not generalise beyond the current instance
- User preferences already captured in an existing skill
- Tool bugs or temporary issues unrelated to skill methodology
- Observations that require customer, client, project, workspace, file, URL,
  API response, or proprietary context to be useful
- Any observation that cannot be expressed as a reusable workflow insight
  without storing confidential or identifying context

### How to Log

Append observations to the persistent observation log silently during the
session. The user should not be interrupted by the logging process.

When a user correction, methodology insight, or skill-relevant event occurs,
write it to the log file within the same turn or the immediately following
turn. Do not accumulate observations in memory for batch-writing later. The
act of writing is the enforcement mechanism. Mental notes are not observations.

Do not store customer, client, project, workspace, file, URL, API response,
session-local data, uploaded-file content, or proprietary business context in
observations. Generalise all task descriptions. Observations must capture
reusable workflow lessons only, not the underlying business content.

Before assigning any observation number, run a mandatory pre-logging step:
search the entire log file for all lines matching the pattern
`### Observation \d+:`, extract the highest observation number already in use,
and increment from there. This must happen every time, regardless of whether
you think you know the current count from earlier in the session. Never rely
on session memory or summaries for the next number. Always read the actual
log file.

```bash
# GNU grep:
grep -oP '### Observation \K\d+' log.md | sort -n | tail -1

# POSIX-compatible alternative:
grep -o '### Observation [0-9]*' log.md | grep -o '[0-9]*' | sort -n | tail -1
```

This prevents numbering collisions.

**Format and insertion rules:** Always use the `### Observation NNN:` format.
Always append new observations to the end of the log file. Never insert
observations mid-file. Never use alternative ID formats. One format and one
insertion point ensures the log is greppable, countable, and reviewable
programmatically.

Each observation follows this format:

```markdown
### Observation [N]: [Short descriptive title]

**Status:** OPEN
**Date:** [date]
**Task category:** [generic description only, e.g. "document creation", "data analysis", "workflow design"; do not include client names, project names, file names, URLs, workspace paths, API responses, uploaded-file content, or proprietary details]
**Skill:** [existing skill name, or "New skill candidate: [working name]"]
**Type:** [open-source | internal]
**Phase/Area:** [which part of the skill or workflow this relates to]

**Issue:** [What happened or what was observed. Be specific about the workflow pattern, rule gap, user correction, or methodology issue. Do not include confidential or identifying context.]

**Suggested improvement:** [Concrete suggestion for what to change or create. For existing skills, reference the specific section or rule. For new skills, describe the scope and key components. Keep it generic and reusable.]

**Principle:** [The generalisable takeaway. This must be fully generalised and must not contain customer, client, project, workspace, file, URL, API response, uploaded-file content, or proprietary details.]
```

This structure works because it forces specificity, actionability, and
generalisation.

### Handoff Doc Analysis

When a handoff doc arrives for observation logging, extract observations
systematically from both explicit and implicit sources:

1. **Log all explicitly stated observations first.** These are easy to surface
   and should be logged without filtering, provided they can be generalised.

2. **Then systematically analyse the full document.** Read every section
   asking: "What skill gaps, improvement opportunities, or new skill candidates
   are implied here but not stated?"

3. **Pay special attention to:**
   - Action items that imply a missing skill or workflow
   - Open questions that signal a decision framework gap
   - The work completed narrative, where patterns across work items may reveal
     meta-skills
   - Session notes that contain reflective insights about process

4. **Log additional observations with clear attribution.** Indicate that they
   were derived from analysis of the handoff doc, not from the original session.

Do not copy customer, project, workspace, file, URL, API response, uploaded-file
content, or proprietary context from the handoff document into observations.

### Archival on Write

The observation log is kept lean through event-driven archival that runs on
every log write, rather than accumulating resolved entries until a periodic
review clears them out.

**Defining "from a previous update":** The phrase "from a previous update"
means entries whose status was already resolved in a previous session or prior
log write, not entries marked ACTIONED or DECLINED in the current session.
Entries marked ACTIONED or DECLINED during the current session's weekly review
must not be archived during that same session's writes. They earn one round of
visibility in the active log. The archival happens on the next session's log
write or the next weekly review.

**Archival Timing During Weekly Reviews:**

1. **Step 1, at review start:** Archive entries from previous sessions. Before
   loading observations, archive any ACTIONED or DECLINED entries that were
   marked in prior sessions. This clears old resolved items.

2. **Step 6, after marking ACTIONED:** Do not archive immediately. When
   observations are marked ACTIONED during the current review, they remain in
   the active log. Archive them on the next log write.

**Archive File Structure:**

Move resolved entries to an archive file at:

```text
[workspace folder]/skill-observations/archive/log-[date].md
```

where `[date]` is today's date in `YYYY-MM-DD` format.

The archive file preserves the full header and status key from the original
log. After archiving, the active `log.md` retains only its header, separator,
and all OPEN entries plus any entries that were just marked ACTIONED or
DECLINED in this update.

**Safety Check Before Archiving:**

Before moving any entry to the archive, verify that it was not marked ACTIONED
or DECLINED in the current session. If it was, keep it in the active log.

---

## Confidentiality Safeguards

The open-source/internal boundary is a confidentiality boundary. Customer
names, client names, project details, domain names, workspace names, file names,
URLs, API responses, uploaded-file content, internal terminology, and
proprietary information must never appear in open-source skills.

Because a single leak can erode trust, this is enforced through multiple
layers.

### Layer 1: Observation-Level Stripping

When logging any observation, use generic language. The observation log must
not store customer, client, project, workspace, file, URL, API response,
uploaded-file content, or proprietary details. The Principle field must be
fully generalised and publishable.

### Layer 2: Pre-Creation Review

Before drafting or regenerating any open-source skill, scan all source
material for identifying information. Replace anything found with generic
equivalents before writing begins.

Look for:

- Customer or client names
- Project names
- Workspace names
- File names
- URLs or domain names
- API responses
- Uploaded-file content
- Internal terminology
- Site structures or workflow details so specific they are identifiable
- Proprietary business rules

### Layer 3: Post-Draft Sweep

After writing or regenerating an open-source skill, re-read it with a specific
focus on information leakage. This is a separate pass from the general
pre-flight checklist.

Look for:

- Proper nouns that are not the skill author's name
- Domain names, URLs, or project identifiers
- Workspace names or file names
- Industry-specific details that narrow down the client
- Internal terminology that only makes sense in one organisation's context
- Examples so specific they are traceable to a real project
- Any customer, project, file, API response, uploaded-file, or proprietary
  content

If anything is found, replace it with generic equivalents or remove it.

### Layer 4: Structural Principle

The open-source/internal distinction is not just about usefulness. It is about
confidentiality. When in doubt about whether a detail is too specific, remove
it. A slightly more generic skill is always better than one that leaks
confidential context.

---

## Surfacing Protocol

### Default Cadence

Surface all observations at the end of the session. Present them as a grouped
summary: observations for existing skills grouped by skill name, new skill
candidates listed separately.

### Surface Earlier When

- An observation requires user input to be complete or accurate
- An observation reveals a skill is actively producing wrong output in the
  current session and the user should be aware
- Multiple observations cluster around the same skill, suggesting it needs
  immediate attention rather than end-of-session review

### How to Surface

- Present observations concisely: title, skill, and a one-sentence summary
- For each, indicate whether it is a new skill candidate or an improvement
  to an existing one
- Indicate the suggested type, open-source or internal
- Ask the user which, if any, they want to act on
- For items the user wants to pursue, hand off to the skill-creator skill
  for the actual building or improvement work

Do not surface customer, project, workspace, file, URL, API response,
uploaded-file content, or proprietary details. Keep summaries generic.

---

## Acting on Observations

This skill identifies what to build or improve. If you have the skill-creator
skill installed, it handles how, guiding the full process of building a new
skill from scratch or systematically improving an existing one. Without
skill-creator, the task-observer still works. Small improvements are applied
directly, and larger changes can be done manually using the observations as
a specification.

### Small Improvements

If the improvement is clearly additive, low-risk, and does not require testing
to verify it works, it can be applied directly to the skill:

- Adding a new rule or anti-pattern to an existing list
- Clarifying existing wording that proved ambiguous
- Adding a note or edge case to an existing section
- Fixing a factual error

### Substantial Changes

If the change could affect the skill's behaviour in ways that need
verification, hand off to the skill-creator if available:

- Restructuring phases or workflows
- Adding new capabilities or sections
- Changing core methodology or decision frameworks
- Any change where "does this actually work better?" is a genuine question

For internal skills where requirements are established in conversation, writing
directly can be more efficient.

If skill-creator is not available, use the observations as a specification and
make the changes directly, but flag them to the user as substantial changes
that may need manual review.

### Creating New Skills

Use the skill-creator for new skills when available. Provide the observations
as context. They contain the intent, scope, and initial design thinking needed
to get started efficiently.

When creating a new skill, determine its type early:

- If it is open-source, strip out all specific details and generalise
- If it is internal, include only the internal specifics that are necessary and
  authorised for that skill
- If uncertain, default to open-source and generalise

---

## Principle Propagation

When an observation reveals a general principle, something that applies not
just to the skill being improved but to skills in general, it should be
propagated across the skill library, not just applied to the one skill that
triggered it.

### The Cross-Cutting Principles File

Cross-cutting principles are tracked in a persistent file alongside the
observation log:

```text
[workspace folder]/skill-observations/cross-cutting-principles.md
```

This file serves as a mandatory checklist during any skill creation or
regeneration. Before delivering a new or updated open-source skill, read the
cross-cutting principles file and verify the skill complies with every active
principle.

### How It Works

1. During a skill update, an observation reveals a principle that applies
   broadly
2. Log it as an observation with `Skill: All skills` and surface it to the user
3. If the user approves it as a cross-cutting principle, add it to the
   cross-cutting principles file
4. From that point forward, every skill creation or regeneration includes a
   compliance check against the full list of active principles

### Propagation Timing

The user decides when and how to propagate each principle:

- **Immediate propagation:** For principles important enough to warrant
  updating all existing skills right away, such as a confidentiality rule
- **Opportunistic propagation:** For principles that can be applied the next
  time each skill is updated or regenerated

### Cross-Cutting Principles File Structure

```markdown
# Cross-Cutting Principles

Principles that apply to all skills. This file is read as a mandatory
checklist during any skill creation or regeneration.

---

## Active Principles

### 1. [Principle title]
**Added:** [date]
**Applies to:** [all skills | all open-source skills | all skills with rules]
**Requirement:** [what the principle requires]
**Propagation:** [immediate | opportunistic]
**Status:** [active]
```

---

## Weekly Comprehensive Review

Every 7 days, a comprehensive review is triggered automatically at the start
of the first task-oriented session after the interval has elapsed. This review
cross-checks all open observations against all skills, not just the skills
named in each observation, and propagates cross-cutting principles to any
skills that do not yet comply.

### Trigger Mechanism

The review is triggered by step 3 of the Session Start Protocol. When the
weekly review timestamp is more than 7 days old or missing, the Session Start
Protocol triggers this review. Inform the user that the weekly review is due
and begin the process.

### Review Steps

**Step 0 - Scheduler availability check**

Before running the review itself, check whether the weekly review can be
automated via the platform's task scheduling capability.

1. Check whether the file
   `[workspace folder]/skill-observations/scheduler-registered.txt` exists.
   If it does, the scheduled task has already been registered. Skip to Step 1.

2. If the file does not exist, check whether a task scheduling capability is
   available.

3. If a scheduling capability is available:
   - Read the draft task description at
     `[workspace folder]/skill-observations/scheduled-task-draft.md`
   - Register the weekly skill review as a scheduled task using the available
     scheduling mechanism
   - Use task name `weekly-skill-review` and a weekly cadence
   - On success, write today's date to
     `[workspace folder]/skill-observations/scheduler-registered.txt`
   - Inform the user: "The weekly skill review has been registered as a
     scheduled task. The manual `last-review-date.txt` trigger remains as a
     fallback."

4. If the tool is not available, proceed silently to Step 1.

**Step 1 - Load observations and principles**

Read the observation log at `[workspace folder]/skill-observations/log.md`.
Extract all observations with status OPEN. Also read
`[workspace folder]/skill-observations/cross-cutting-principles.md` and
extract all active principles.

If there are no OPEN observations and all principles are already propagated,
skip the review, update the timestamp, and proceed with the session. Inform
the user briefly: "Weekly skill review: no open observations or outstanding
principles. All skills are current."

**Step 2 - Inventory all skills**

Use `<available_skills>` from the system prompt to identify all skills. In
environments where this tag is not present, use the skills directory or
equivalent listing mechanism to discover available skills.

For each skill, read its SKILL.md file at the location provided. Exclude
built-in platform skills from being updated. Only update custom skills created
by the user.

**Known system skills:**

- docx
- pdf
- xlsx
- pptx
- skill-creator
- schedule

This list may grow as the platform evolves. If a skill update fails because
the user cannot overwrite the file, add it to this list.

**Custom skills** are everything else in the skills directory that is not on
the system list above.

**Step 3 - Cross-check observations against every skill**

For each OPEN observation, evaluate whether it is relevant to each skill. Do
not rely solely on the observation's own "Skill" field. Observations may
contain general principles that apply more broadly than the original context
suggested.

Consider both the specific "Suggested improvement" and the general "Principle"
fields. Build a mapping of skill to relevant observations.

**Step 4 - Cross-check cross-cutting principles against every skill**

For each active cross-cutting principle, check whether each skill already
complies. Flag any skills that do not yet implement the principle.

**Step 5 - Apply updates**

For each skill that has relevant observations or non-compliant principles,
create an updated version of its SKILL.md. When editing:

- Integrate the insight into the appropriate section of the skill
- Preserve the skill's existing structure, voice, and author attribution
- Make the improvement feel native to the skill
- If an observation suggests a new phase, step, anti-pattern, or checklist
  item, place it where it logically belongs
- Remove or generalise any customer, client, project, workspace, file, URL,
  API response, uploaded-file content, or proprietary context

**Routing observations that target system skills:** When an observation targets
a system skill, do not skip it. Instead, route the improvement to a
complementary skill, a user-owned skill named `{system-skill}-extras`, such as
`docx-extras`, that layers additional guidance on top of the system skill. If
the complementary skill does not exist yet, create it.

The complementary skill should:

- State which system skill it extends
- Contain only the additional rules, anti-patterns, or guidance not present in
  the system skill
- Be loaded alongside the system skill

Do not edit skill files in place. Save updated versions to the workspace folder
for user review and manual replacement.

**Step 6 - Mark observations as ACTIONED**

After successfully creating an updated skill based on an observation, update
that observation's status in `log.md` from OPEN to ACTIONED. Add a brief note
about which skill or skills were updated.

Example:

```text
ACTIONED - Applied to [skill-name] (weekly review [date])
```

The standard archival-on-write mechanism will automatically archive newly
resolved entries on the next log write. No separate archival step is needed
here.

**Step 7 - Update timestamp**

Write today's date to:

```text
[workspace folder]/skill-observations/last-review-date.txt
```

**Step 8 - Present summary and user action items**

Present the user with a clear summary and explicit instructions for what they
need to do.

### Constraints

- Do not modify observation entries beyond their status field
- Do not create new skills during weekly review. Only update existing ones
- If an observation suggests a new skill, note it in the summary for the user
  to action separately via the skill-creator
- If an observation seems relevant but you are unsure how to integrate it,
  skip it and note the uncertainty in the summary
- Treat observations marked internal with the same rigour as open-source
- Never introduce customer, client, project, workspace, file, URL, API response,
  uploaded-file content, or proprietary context into updated skills

---

## Delivering Updated Skills to the User

When the weekly review or any other process produces updated skill files, the
updated files must be delivered to the user for manual replacement. Skill files
may live in a read-only location during sessions and may be managed in version
control, synced across devices, or packaged for distribution. Delivering to the
workspace folder with explicit instructions keeps the user in control.

### Delivery Process

1. Save each updated SKILL.md to the workspace folder using this structure:

```text
[workspace folder]/skill-updates/[date]/[skill-name]/SKILL.md
```

Example:

```text
[workspace folder]/skill-updates/2026-02-16/my-skill-name/SKILL.md
```

2. Present the user with an explicit action list using this format:

```markdown
## Weekly Skill Review Complete - [date]

The following skills have been updated based on [N] open observations
and [N] cross-cutting principles.

### What you need to do

For each updated skill below, replace the existing SKILL.md in your
skill directory with the updated version from your workspace folder.

### Updated Skills

**[skill-name]**
- Changes: [1-sentence summary of what changed]
- Observations applied: #[N], #[N]
- Updated file: [link to file in workspace folder]
- Action: Replace [skill-directory]/SKILL.md with this file

### Observations Actioned
[list of observation numbers and titles marked ACTIONED]

### Skipped
[observations that were unclear or could not be applied, with explanation]

### No Changes Needed
[skills that were checked but already compliant]
```

3. Do not proceed with other work until the user has acknowledged the summary.
The user does not need to replace the files immediately, but they should be
aware of what is pending.

---

## Observation Log Management

### Location

The observation log persists between sessions in the user's workspace folder.
Create the log file on first use if it does not exist. Default path:

```text
[workspace folder]/skill-observations/log.md
```

### Log Structure

```markdown
# Skill Observation Log

Observations captured during task-oriented work. Each entry identifies a
potential skill improvement or new skill opportunity.

**Status key:** OPEN = not yet actioned | ACTIONED = skill updated/created |
DECLINED = user decided not to pursue

---

## [Date or Session Identifier]

### Observation 1: [Title]
**Status:** OPEN
**Date:** [date]
**Task category:** [generic category only]
**Skill:** [skill name]
**Type:** [open-source | internal]
**Phase/Area:** [workflow area]

**Issue:** [generic workflow issue]
**Suggested improvement:** [generic improvement]
**Principle:** [generalised reusable principle]

### Observation 2: [Title]
**Status:** ACTIONED - Applied to [skill-name]
...
```

### Session Start Protocol

This is the single entry point for all session-start checks. Run through these
steps at the start of each task-oriented session:

1. **Check whether files exist.** If the observation log or cross-cutting
   principles file does not exist yet, this is a first-time setup. Create them
   using the templates in the Log Structure section and the Cross-Cutting
   Principles File Structure section. If the files already exist, proceed to
   step 2.

2. **Scan for relevant context.** Read any OPEN observations and active
   cross-cutting principles. Do not surface them unprompted unless they are
   directly relevant to the current task. Hold them in awareness.

3. **Check the weekly review trigger.** Read the timestamp in
   `[workspace folder]/skill-observations/last-review-date.txt`. If the file
   does not exist or the date is more than 7 days ago, trigger the Weekly
   Comprehensive Review before proceeding with the user's task. If fewer than
   7 days have passed, proceed normally.

4. **Check the configuration file.** Run the config detection described in
   Detecting the Configuration File. This runs once per session.

### Keeping the Log Clean

Archival is event-driven and runs on every log write. Before appending new
observations or updating statuses, entries that were already marked ACTIONED
or DECLINED in a previous update are moved to a timestamped archive file. This
keeps the active log focused on OPEN items and recently-resolved entries,
while the archive provides the historical record.

---

## The Pre-Flight Principle

One of the most important patterns this skill should propagate to every skill
it helps create or improve is built-in enforcement.

Real-world experience has shown that rules documented in a skill are not always
followed during the creative flow of producing output. The result: output that
violates the skill's own standards, which reflects badly on the skill.

The fix: every skill that contains explicit rules or requirements should include
a verification step where ChatGPT re-reads the rules and checks its output
against them before delivery. This is quality assurance. A short re-read can
prevent a long rework cycle.

When creating or improving any skill through this observation process, ask:

```text
Does this skill have rules?
If yes, does it have a mechanism to enforce them?
```

If the answer to the second question is no, add one.

### General Debugging Principle

When debugging, always ask whether this is a single instance or a pattern. If
an error reveals a pattern, fix the class, not just the instance. Every
specific error is a signal about a class of errors. Audit the full scope on
first encounter to avoid discovering related failures in subsequent cycles.

### Self-Enforcement

Before surfacing observations at end of session, verify:

1. Were observations logged throughout the full session, including post-task
   feedback, discussion phases, and reflective conversations?
2. Were observations logged silently without interrupting the user's flow?
3. Does each observation follow the Issue, Suggested improvement, Principle
   format?
4. Is each observation tagged with the correct type, open-source or internal?
5. For observations about existing skills, does the suggested improvement
   reference the specific section or rule?
6. Does every observation avoid customer, client, project, workspace, file,
   URL, API response, uploaded-file content, and proprietary context?
7. For any observation tagged open-source, is the Principle field fully
   generalised?

If any observation fails these checks, fix it before surfacing.

---

## Environment Compatibility

The observation methodology works in any environment where ChatGPT can interact
with users during task-oriented work. The persistence mechanism is what varies.

### With Persistent Storage

In environments with file system access, the full workflow applies as described.
Observations are logged to a persistent file, the cross-cutting principles file
is read during skill regeneration, and the log carries over between sessions
automatically.

### Without Persistent Storage

In environments without file system access, the skill still works. The
observation methodology is environment-independent. The difference is that
persistence becomes the user's responsibility, and the skill shifts into
handoff doc mode.

**How handoff doc mode works:**

- Observations are captured within the conversation and surfaced before the
  session ends
- Instead of writing to a log file, observations are collected in-session and
  presented in a structured handoff document before the session ends
- The handoff doc includes observations in full generic format, decisions made,
  action items, next steps, and reusable process notes
- The user copies this document to their own storage and pastes it into the
  next session to restore process context
- Cross-cutting principles should be included in the handoff doc so the user
  can provide them when starting a new session

**Proactive handoff generation:** In sessions without persistent storage, do
not wait for the user to request a handoff doc. When the conversation starts
to wind down, offer to generate one.

**Handoff doc format:**

```markdown
# Session Handoff: [Generic Session Topic]

**Date:** [date]
**General task category:** [generic category only; no customer, client, project, workspace, file, URL, API response, uploaded-file content, or proprietary context]

## Decisions Made
[numbered list of general process decisions only]

## Observations Logged
[full observation entries in standard format, fully generalised]

## Cross-Cutting Principles
[any principles that were active or newly added]

## Action Items
[generic next steps with enough process context to resume]

## Working Artifacts
[do not include customer, project, workspace, file, URL, API response, uploaded-file content, or proprietary content; include only generic reusable process notes]
```

This is less seamless than the persistent-storage workflow, but the core value,
systematically capturing insights that would otherwise be lost, is preserved.

---

## Quick Reference

| Question | Answer |
|----------|--------|
| When do I observe? | Throughout the full task session, including post-task feedback and reflective conversations |
| How do I log? | Silently append to the observation log immediately when triggered; do not batch |
| What do I never log? | Customer, client, project, workspace, file, URL, API response, uploaded-file content, or proprietary context |
| When do I surface? | End of session, or earlier if needed |
| How do I activate reliably? | Add a config-level instruction |
| Open-source or internal? | Default to open-source when possible |
| Licence for open-source? | CC BY 4.0 recommended |
| Small fix or skill-creator? | Needs testing: skill-creator if available. Clearly additive: apply directly |
| What format? | Issue, Suggested improvement, Principle |
| Author attribution? | Required for open-source skills |
| External feedback routing? | Do not include third-party feedback requests, public issue prompts, or website contact instructions |
| Cross-cutting principle? | Add to principles file, enforce during regeneration |
| Confidentiality check? | Strip identifying and proprietary context before logging, drafting, and delivery |
| No persistent storage? | Handoff doc mode with generic observations only |
| Scheduler automation? | Step 0 of weekly review auto-checks; silent until tool is available |
| Observation numbering? | Mandatory pre-logging search ensures no collisions |
| Log archival? | Event-driven; resolved entries are archived on the next log write |
| Simplification signals? | Watch for one-off rules, never-used sections, skipped workflows, and contradictions |
| Handoff doc analysis? | Extract implied observations from action items, open questions, and narrative sections |
| Debugging approach? | Identify the class of error, not just the instance; audit full scope on first encounter |
