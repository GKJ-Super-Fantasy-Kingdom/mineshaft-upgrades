# Contributing to Mineshaft Upgrades

## Report a Bug

Include the mod version, Super Fantasy Kingdom build, kingdom, input method, relevant companion mods, and steps to reproduce the behavior. Share a sanitized log excerpt when it helps.

## Build and Test

Use the .NET SDK, Python 3, the selected game build, and a BepInEx 5 profile. In PowerShell, set both paths for the build, dependency-backed tests, and packaging.

~~~powershell
$env:GameDir = 'C:/path/to/Super Fantasy Kingdom'
$env:ProfileDir = 'C:/path/to/BepInEx profile'
dotnet build MineshaftUpgrades.csproj -c Release
python package.py
~~~

The game directory contains `Super Fantasy Kingdom_Data/Managed`. The profile directory contains `BepInEx/core`. Install any Python dependencies required by the package recipe. See `tests/` for this mod’s checks. Use a reviewed private player and copied saves for authorized live tests.

## Submit a Change

Keep the change focused, include the checks run, and update both README guides when player behavior changes. Keep private notes under `.local/`, temporary files under `.tmp/`, and generated QA state outside Git.

## Commit Messages

Use a lowercase Conventional Commit type and an optional component scope for commit subjects and pull request titles. For example, `fix(ui): restore selection after closing the panel`, `test: cover Continue in both kingdoms`, or `chore(release): prepare 0.1.1`. Use `feat` for a new capability, `fix` for corrections, and `docs`, `test`, `refactor`, `perf`, `build`, `ci`, `chore`, `style`, or `revert` for the matching work. Put `!` before the colon for a breaking change. Apply the standard to new work and preserve existing shared commits and release tags. [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)

To enable the bundled `commit-msg` hook in a new clone, check `git config --show-origin --get core.hooksPath` and inspect the existing Git hooks. When the clone has no custom hook setup, run `git config --local core.hooksPath .githooks` from its root with Python 3 available. The hook accepts Git's default subject during a real merge and valid local autosquash subjects. Finish autosquash before landing the commits.

The advisory **Check PR title** job runs for pull requests into `main`, including title edits. GitHub can show both runs when the title changes on the same commit. Use the latest run to check the current title.
