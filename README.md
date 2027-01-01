# Agent Workflows

Reusable workflows for building software with AI agents, where one human maintainer stays in charge and the agents work like junior engineers: they ask before they build, write a spec the maintainer approves, test first, and hand back a pull request that only the maintainer merges.

Everything here is plain Markdown, so any agent can follow it: Claude Code, GitHub Copilot, ChatGPT, or another tool. The skills under [`skills/`](skills/) also carry the frontmatter that Claude Code, Codex and Copilot use to load them automatically.

## What's Here

| Path | What it is |
| ---- | ---------- |
| [`principles.md`](principles.md) | The rules every agent follows, in every project |
| [`workflows/feature-delivery.md`](workflows/feature-delivery.md) | The lifecycle: requirements, spec, approval, test-first build, PR, merge |
| [`roles/`](roles/) | What a [junior engineer](roles/junior.md) and a [reviewer](roles/reviewer.md) may and may not do |
| [`skills/`](skills/) | Step-by-step procedures, one per step of the workflow |
| [`stacks/`](stacks/) | Optional conventions for specific stacks ([React](stacks/react.md), [Go + GraphQL](stacks/go-graphql.md)) and [cloud agent sessions](stacks/cloud-sessions.md) |
| [`templates/`](templates/) | A project [`AGENTS.md`](templates/AGENTS.md), a [spec issue](templates/spec-issue.md) and a [PR body](templates/pull_request_template.md) |
| [`install.sh`](install.sh) | Copies a tagged version into a project |

### Skills

| Skill | Use when |
| ----- | -------- |
| [`gather-requirements`](skills/gather-requirements/SKILL.md) | Starting any new feature, enhancement, fix, or milestone |
| [`write-spec`](skills/write-spec/SKILL.md) | Requirements are agreed and a spec issue is needed |
| [`implement-spec`](skills/implement-spec/SKILL.md) | A spec is approved (or is `hands-on`) |
| [`write-tests`](skills/write-tests/SKILL.md) | Writing or changing any test |
| [`review-pr`](skills/review-pr/SKILL.md) | Reviewing a PR, including private self-review. Legacy spec calls route to review-spec |
| [`respond-to-review`](skills/respond-to-review/SKILL.md) | Review feedback arrives on your own spec or PR |
| [`write-skill`](skills/write-skill/SKILL.md) | Defining a reusable procedure and its evaluation cases |
| [`review-skill`](skills/review-skill/SKILL.md) | Checking a skill’s routing, instructions and examples |
| [`review-spec`](skills/review-spec/SKILL.md) | Reviewing a spec or privately checking a draft |
| [`debug-problem`](skills/debug-problem/SKILL.md) | Investigating a reported failure |
| [`edit-prose`](skills/edit-prose/SKILL.md) | Editing engineering comments, requirements and review text |
| [`write-documentation`](skills/write-documentation/SKILL.md) | Writing guides and READMEs |
| [`review-documentation`](skills/review-documentation/SKILL.md) | Checking reader comprehension and technical claims |

## Context Lifecycle

Agents preserve material decisions and progress in existing authorized project artifacts so phases can resume independently. At substantial boundaries they evaluate whether a fresh session would help and, if appropriate, recommend one with a continuation prompt and any approval prerequisite. Resets are optional; targeted retrieval never replaces verification or relaxes approval, quality or hands-on boundaries. Before a spec exists, a portable chat summary supports resumption. See [feature delivery](workflows/feature-delivery.md#context-lifecycle) for the full rules. No provider-specific session tools or additional context store are required.

## How a Project Adopts It

The shared files say *how* to work. Each project's own `AGENTS.md` says *who* and *what*: the maintainer, the labels, the check command, the domain docs, and any local rules. Shared skills read those values from it, so they never need editing per project.

1. **Install a pinned version** from the project root with Git, a POSIX shell and Python 3.11+. Read [upgrade and discovery](#upgrade-and-check-discovery) first if any checkout needs copy mode.

   ```sh
   # Set TAG to the selected release before running.
   curl -fsSL "https://raw.githubusercontent.com/deepconcern/agent-workflows/${TAG:?}/install.sh" | sh -s -- "$TAG"
   ```

   This copies the docs into `.agent-workflows/` (with a `VERSION` file) and the skills into `.claude/skills/`, with a second view in `.agents/skills/`. Commit all three directories. Agents then read local files, with no network needed, and the copy changes only when you rerun the installer.

2. **Write the project's `AGENTS.md`** from [`templates/AGENTS.md`](templates/AGENTS.md). Fill in the Workflow Settings table and keep only what is specific to the project: stack, commands, layout, and local rules.

3. **Add the GitHub templates**: copy [`templates/spec-issue.md`](templates/spec-issue.md) to `.github/ISSUE_TEMPLATE/spec.md` and [`templates/pull_request_template.md`](templates/pull_request_template.md) to `.github/pull_request_template.md`, then add any project sections (such as domain rules). Create the labels listed in the workflow.

4. **Point other agents at it.** `CLAUDE.md` can be the single line `@AGENTS.md`. `.github/copilot-instructions.md` should only point to `AGENTS.md`. For a chat assistant without the repo, share the links to the tagged files.

To change a shared rule, merge a classified PR here. After a new release is published, re-run the installer in each project when you choose. Don't edit the installed copies: the next install overwrites them. A project rule that differs from a shared one goes in the project's `AGENTS.md`, which wins.

## Optional skill groups

The installer always includes core skills. To add gameplay review, commit
`agent-workflows.toml` at the consuming project's root before running the installer.

```toml
[skills]
groups = ["game-development"]
```

Run the pinned installer as above. Check that both skill directories contain
`game-design-review/SKILL.md` and that both manifests list it once. Add this
row to the project's `AGENTS.md` skills table so agents without automatic
discovery can follow the same procedure.

| Skill | Use when |
| --- | --- |
| Game design review | If installed, read `.agents/skills/game-design-review/SKILL.md` for gameplay critiques and when discussing gameplay rules, gathering their requirements or reviewing their specs. Surface material conflicts within the current task. |

The next successful install removes managed optional entries when you remove
the group or file. Use `groups = []` for core only. The installer leaves
project-owned skills and configuration alone. Repeated group names have no
extra effect. The only supported setting is `skills.groups`, an array of known
group names. The only group today is `game-development`. Fix unknown keys,
invalid TOML or broken configuration links and retry. Failed validation leaves
the installed version intact.

## Versioning

Releases are tagged `vMAJOR.MINOR.PATCH`. Each PR targeting `main` needs exactly one release label. The author proposes the label and the maintainer reviews it before merging.

| Label | When to use it |
| --- | --- |
| `release: major` | Changes required agent behavior or compatibility, such as adding a required step or renaming a skill. Describe the compatibility impact in the PR. |
| `release: minor` | Adds a backward-compatible skill, stack, or template. |
| `release: patch` | Fixes or clarifies the distribution without changing required behavior. |
| `release: none` | Changes repository maintenance only, with no effect on installed files or installer behavior. |

For a release, include a **Release notes** section in the PR. GitHub Actions tags the merged revision and publishes its notes after the maintainer merges. Projects stay on the tag they already installed until they explicitly update it. See the [changelog](CHANGELOG.md) and the [activation and recovery guide](https://github.com/deepconcern/agent-workflows/blob/main/docs/releases.md).

## Upgrade and check discovery

Use the installer from the same release tag you are installing. It requires Git, a POSIX shell and Python 3.11+ with its standard library. Older pins remain unchanged. Before upgrading, check `python3 --version` and fetch the installer for the new release. Python 3.11 is required even for core-only installs. Run `sh install.sh <tag> <project-dir>` for relative directory links or append `--copy` for real directories. Use copy mode if any checkout turns links into text files, including Windows with `core.symlinks=false`. Rerun with the same tag to switch modes.

Commit `.agent-workflows/`, `.claude/skills/` and `.agents/skills/` together. Review your project-owned AGENTS.md against the updated template. Existing consumers can still call review-pr for a spec. Keep project customizations outside managed files.

The installer tracks Claude entries in SKILLS and the second view in AGENTS_SKILLS under `.agent-workflows/`. A legacy installation owns only its listed Claude entries. On a collision inspect the reported path and reconcile or rename your local skill before retrying. Never claim an unrelated skill by editing the manifest. An unsupported link probe leaves the previous version intact. Retry with `--copy`. After a reported copy or replacement failure, correct the cause and rerun. If rollback itself fails, inspect the reported recovery directory before retrying.

Before downgrading to a Claude-only installer, use `.agent-workflows/AGENTS_SKILLS` to identify and remove only the managed entries in `.agents/skills/` (unlink symlinks without following them). The older installer discards this manifest and leaves those entries behind, blocking a later upgrade.

From a relocated checkout, check the skill list in each available client. Ask which test procedure applies to a public behavior change, then open its local SKILL.md and the worked examples linked from edit-prose. Claude Code uses `.claude/skills/`, Codex uses `.agents/skills/` and Copilot can discover both. Record client version, selected path, duplicate names and missing clients. Duplicates are acceptable only if both load identical instructions and references. Without a client, follow the installed guide links offline. This checks files only.
