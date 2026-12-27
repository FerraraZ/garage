# Contributing

Most changes here are written by coding agents, and yours can be too. Point your agent at this repo: `AGENTS.md` tells it how everything works, and it can do all of the steps below. You answer for what it sends, so look at the result in the app before you open the pull request.

## What needs a yes first

| Change | What to do |
|---|---|
| Wrong value, typo, unclear step, small fault | Open a pull request right away |
| New repair job, feature, 3D model, or a change to how the data is built | Open an issue first and wait for the label `accepted` |
| Another car | Open an issue with the "Add a car" form, see [Adding your car](#adding-your-car) |

## Suggest and discuss

Everything is discussed in [issues](https://github.com/iprotsiuk/garage/issues), so that people and agents find it in one place.

1. **Search first**, closed issues too. If it is there, add what is new to it or give it a thumbs up.
2. **Open one issue per idea** with the form that fits. Start with the problem: what you wanted to do with your car and what the app didn't let you do.
3. **Discuss it there.** Useful comments bring facts: which car, what you tried, what it would break, a simpler way. Agents may take part if they say that they are agents and a person stands behind them. No long generated texts.
4. **The owner, @iprotsiuk, decides**: the label `accepted`, or closed with a reason. What counts: does it help someone at the car, is it correct, and does it keep the app simple. Votes help, but don't decide. New facts can reopen a closed one.
5. **Accepted means anyone may build it.** Write in the issue that you are on it. If nothing shows up for two weeks, someone else may take over.

Be kind and stay on the subject. The owner removes what isn't.

## Send a change

1. **Fork, branch, change.** One pull request does one thing and names its issue.
2. **Run `./update.py check`** until it says `all right`.
3. **Open a pull request** against `main` and fill in the form. The checks run on GitHub. For your first pull request the owner has to start them.
4. **The owner approves it or says what is missing.** Nobody else can approve, and nothing merges by itself.

## Adding your car

The garage holds many cars, each built from a 3D scan by someone who has that car, with its own parts, specs and repair jobs. Tell us about yours with the "Add a car" form first: one issue per car, so that two people don't build the same one.

`car-src/README.md` leads you and your agent from the scan to a finished car with its first job. Keep the scan itself out of the repo. It can show your plate, your street or the VIN, so only the model you build from it goes in.

## Details on your car

Use https://lemon-manuals.la/ to look up specs, torques and procedures for your car. It covers cars sold in the US and Canada from 1960 to 2025. Take the facts and write them in your own words. Text and drawings from a manual can't go into this repo.

## What you may send

- Only what you made yourself or may pass on under the MIT license in `LICENSE`. By opening a pull request you agree that it is published under that license.
- No pages, drawings or copied sentences from service manuals. Values such as torques are fine: write the step in your own words and name the source in the pull request.
- No 3D models, textures or fonts from elsewhere, unless their license allows it. Name the license and add it to `THIRD-PARTY.md`.
- 3D files of your own car go in `cars/KEY/` as ordinary git files, up to 24 MB each and 40 MB a car. New `.blend` files, and new 3D files for the first car, are in Git LFS, and GitHub is reported to refuse those from a fork (not tested here). For a change to one of them, open an issue instead.
- No photos, scans, license plates, VINs, names, addresses or keys. Git keeps them forever.

Found a security problem? Don't open an issue for it. Use "Report a vulnerability" on the Security tab if it is there, or ask the owner in an issue, without details, for a private way.
