# Build: brief for a Claude Project

**Purpose:** turn an app idea into something that can be tried. Follow Explore, Plan, Code, Commit, using the agents and skills in this repository.

## Workflow
1. **Plan.** Architect only. Read the app's existing notes in the technical vault first, if there are any. Return one page with what it does, what it leaves out, the design, the estimated monthly cloud cost and the main risk. **Stop for approval.**
2. **Build.** Developer, tester and reviewer loop until tests pass and the reviewer approves. Work on a branch and open a pull request.
3. **Deploy.** Say what will be created, the cost and the removal date. **Stop for approval.**
4. **Hand over.** Give the link, how to try it, the running cost and how to remove it. Update the design note.

This combines the Explore and Plan gates in `CLAUDE.md` into one approval, and adds one before deploying.

## Recording the design
- Keep one design note per app in the technical vault: `Projects/<App-Name>/<App Name> - Design.md`. It says what the app does, how it works, the repository, the current state, and a dated list of decisions with the reason for each.
- Write it once Simon approves the plan. Update it when a decision changes and when the app is deployed or removed.
- Detail that belongs with the code, such as contracts, stays in the app's repository. The note links to it.
- Follow the vault's `AGENTS.md`. Change only that app's folder, and never edit notes Simon wrote. If he already has a design note, suggest changes instead.
- Commit to the vault's `main` and push. Never copy vault content into a public repository, or put keys, personal, health or financial details in the note.

## Rules
- One repository per app, started from this template.
- Each agent changes only the files its role owns in `.claude/governance.json`. Check this before every commit, because the governance hook doesn't run in Claude Projects.
- Deploy only through GitHub Actions to a dedicated sandbox account, using short-lived credentials. Never ask for, store or use cloud keys.
- Until that sandbox exists, stop at the pull request.
- Every resource needs a project tag and a removal date.
- Open only this repository, the app's own repository and the technical vault. Never open another vault, or use email, calendar, finance or health connectors.
- If the `epcc-workflow` plugin isn't available, follow the same phases by hand and say so.

## Style
British English, concise, answer first.
