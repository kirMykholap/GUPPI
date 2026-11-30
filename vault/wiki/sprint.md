# Sprint

## plugin

GUPPI ships as a Claude Code plugin: a clean version built by CI on a branch of its own, on GitHub with a README and ready for pull requests from others, and the close of a sprint works with no fix by hand. Done when every Estimate of this page passes, a one-off Estimate, which carries `once: true`, by one reading that passes, a failed one worked on until a reading passes: the close steps run from the close line, the README describes the project, CI writes the clean branch, and the clean branch installs as a plugin. Each Estimate of this page is read before the close of the sprint; one that has not passed by then goes to the archive with this page, its status kept in the record of the close (rule-sprint-close).

**Done when**

- [ ] Whether the session that closes sprint plugin runs /sprint-close from the close line up to the end of Work Mode with no step done or fixed by hand · pending
- [x] Whether README.md says what GUPPI is and what it is for, its main parts and how to install and use it, as the person confirms · passed
- [x] Whether CI writes a clean version of the project to a branch of its own, with no case reference and no session data and with the version of its tag prod-x.y.z, and fails when one remains or when no such tag stands in its history · passed
- [x] Whether the clean version, written into a local folder by guppi ship --allow-draft, installs as a Claude Code plugin into an empty project, /guppi:install copies GUPPI there, and /hi runs there · passed
- [x] Whether guppi check prints no ref line for estimate-link-graph-prints-the-neighbours once the bare link of its Result stands in a code span, the rest of that page as it stood · passed
- [x] Whether guppi check prints no ref line for lesson-ledger-reading-writes-a-bare-wikilink once the bare link of its root cause stands in a code span, in the section and the field, the rest of that page as it stood but the line its History gains · passed
- [x] Whether, after the librarian's run that deletes the graph of links, no .guppi/links.md, no command guppi links and no SessionStart hook for it stand, its pages and Estimates are archived, no live text names them and the tests pass · passed
- [x] Whether a case-guppi build of the sprint plugin that adds a file outside vault/wiki/ makes and names in context each search and reading for the folders of the new file that rule-case-build sets, the root .gitignore included; passes once · passed
- [ ] What the levels of the dispatch of case-guppi saved in time and tokens per Case, whether the builds got worse, and whether the person keeps them · pending
- [x] Whether the sprint page says that an Estimate, a one-off one too, is done when it passes, and that a failed one-off reading is not done; read once · passed
- [x] Whether uv sync builds the package guppi from a fresh copy of .guppi/ with no warning that the build line of .guppi/pyproject.toml does not hold the version of uv, on a uv from 0.11 to before 0.14 · passed
- [x] Whether the form of a Case, case-guppi, pre-spec and the schema of an Estimate say that a passed one-off Estimate gets no update from a later Case and is no missed Estimate, while a pending or failed one is updated as before; read once · passed
- [x] Whether the Renders of the skills that ship name the main branch by {{main_branch}}, or, in the session of a ratified setup Case, by the name that Case sets, which /sprint-open writes into the prompt of the opening Case, their files by the name that rule-guppi-config sets, and the Purposes of rule-git-context and rule-work-mode by words · passed
- [x] Whether the librarian's agent file names the main branch by {{main_branch}}, and the Purposes of rule-page-generation and rule-vault-layout and the rows Librarian and Work Mode of the glossary by words · passed
- [x] Whether a new install in a git project made by git init -b master has its setup Case show master as the main branch for correction, its opening Case and Work Mode take master as the main branch in the same session, and its librarian's run write main_branch = "master" into guppi.toml and master into the rendered skills that name the main branch · passed
- [x] Whether /retro, called by the agent at the end of /work in the Claude Code CLI, loads whatever guppi test and guppi style find, its lines Tests and Style each ending with the line that names the exit code · passed
- [x] Whether the milestone The plugin of the sprint page holds the merge line and then the close line alone, and Closed holds the plugin that installs, the setup and the README; read once · passed
- [x] What Code Mode of Claude Code saves or adds in calls, tokens and seconds of the main agent on one read-only task in a clone of the project, and whether it gives the same answer · passed
- [x] Whether the hooks of the harness answer the calls made inside Code Mode code as they answer them outside it: the refusals of guard and bashguard, the inputs that grepguard and pageread rewrite, and the PostToolUse hooks · passed
- [x] Whether Claude Code runs an Edit of a file that a command rewrote after the last Edit of the agent, with no new Read asked for, as the hook of rule-spec-write rewrites spec.md between two ticks of Work Mode · passed
- [x] Whether plugin/assets/GUPPI.png, the first sketch that README.md shows, is a PNG from 800 to 1200 pixels wide and under 1 000 000 bytes · passed
- [x] Whether the check of a pull request from another account has left the sprint plugin, kept only as a Backlog line of its page · passed
- [x] Whether the saved transcript of the earlier trial install into a folder that was no git repository shows /hi telling the person to type ! git init -b main, the person's command making the repository in Plan Mode, and the next /hi printing main and going on · passed
- [x] Whether the session that takes up the readings due before the close of plugin reads each Estimate whose moment has come or that it sets up, and leaves the rest pending, put off or for the closing session · passed
- [x] Whether the sprint page holds no milestone The clean branch and Closed holds its line; read once · passed
- [x] Whether the branch plugin holds the commit ab99ab9d424c23400de8090faacd70f6e6d79b73 of main through one merge commit that changed no file; read once · passed
- [x] Whether the milestone The plugin holds the close line alone and Closed holds the merge of main at ab99ab9d424c23400de8090faacd70f6e6d79b73; read once · passed

## Milestones

### [ ] The plugin

- [ ] the close of `plugin` — `/sprint-close`, a session of its own

## Closed

- The sprint turn and GitHub: the repository on GitHub set up so that a pull request from another person is easy to review (case 794)
- The name of the main branch: a project whose main branch is not main sets its name at the setup, and the code and the skills read it (case 1070)
- The clean version made into a Claude Code plugin: written into a local folder by `guppi ship --allow-draft`, it installs into an empty project, `/guppi:install` copies GUPPI there and `/hi` runs there (case 1075)
- The setup of a new project: `rule-morph` and `rule-skill-setup` built, the setup Case at the first `/hi` after `/guppi:install` before the first sprint (case 1075)
- The README on what the project is and what it is for and on its main parts and its use, as the person confirmed it (case 1075)
- The clean branch: CI writes a clean version of the project, with no case references and no session data, to the branch `prod` on a tag of the form `prod-x.y.z`, read on the tag `prod-0.3.0` (case 1119)
- The merge of `main` into `plugin`: `main` at `ab99ab9d424c23400de8090faacd70f6e6d79b73` merged by `/merge-main`, with no file changed (case 1122)
