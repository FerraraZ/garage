# How this project is run

The garage should keep going without any single person. This page says who decides, how someone becomes a maintainer, and what happens if the owner leaves.

## Today

@iprotsiuk owns the repo and is the only maintainer. AI agents do most of the reviewing and merging for the owner. The steps up to approver of a car are in [CONTRIBUTING.md](CONTRIBUTING.md#from-contributor-to-approver); this page has the last one.

Only the owner can do these today, so they would stop if the owner left: change GitHub settings and access, publish new versions of the app page, and run the agents that review.

## Become a maintainer

A maintainer can approve and merge changes to the whole repo.

| What you need | |
|---|---|
| Time | Collaborator for 3 months |
| Work | 15 merged pull requests |
| Reviews | 10 reviews of others' pull requests that found something or tried it out |
| Care | Your values had sources, and unsafe steps never got past you |

Open an issue called "Maintainer: your GitHub name", or have another maintainer propose you. It stays open for 7 days so that anyone can speak up. Then the maintainers vote, and more than half have to agree. While the owner is active, the owner has to agree too. A person has to stand behind the account, and agents can't be maintainers themselves.

## How maintainers decide

1. **Everyday changes:** one maintainer or approver who didn't write it reads it and merges it.
2. **Bigger changes**, such as how the app or the data works: an issue that is open for 3 days. If nobody objects, it's decided.
3. **No agreement:** maintainers vote for 7 days, one vote each, and most votes win. The owner breaks a tie while active. Without the owner, a tie means no change.
4. **Two thirds of the maintainers** have to agree to change this page, take away someone's maintainer role, or move the repo.

No vote gets around these: every value has a source, what isn't confirmed says so, safety steps stay in, and nobody approves their own change. What people sent in stays theirs, so its license can't be changed without them.

A maintainer who does nothing here for 6 months steps back to contributor, and can return by asking.

## If the owner leaves

**On purpose:** the owner says so in an issue, 30 days ahead if possible, and hands the repo, the app page and the agents' work to the maintainers.

**Goes quiet:** when the owner has done nothing here for 60 days, any maintainer opens an issue that mentions them. After 14 more days without an answer, the maintainers decide without the owner, by the rules above. An owner who comes back is a maintainer again.

**Can't be reached, and nobody has the access that is needed:** the maintainers, or any contributors if there are none, continue in a copy of the repo and say so in Discussions. The [licenses](README.md#license) allow that at any time. Keep the credits, and agree on one copy, so that the cars stay together.
