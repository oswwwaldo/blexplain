# Usage: ./release.ps1 patch   (or minor, or major)

param(
    [ValidateSet("patch", "minor", "major")]
    [string]$Bump = "patch"
)

$ErrorActionPreference = "Stop"
$PSNativeCommandUseErrorActionPreference = $true

if (git status --porcelain) {
    throw "Commit your changes first, then run this again."
}

uv run pytest
uv version --bump $Bump
$version = uv version --short

$readme = Get-Content README.md -Raw
$pattern = '(?<=Early release \(`)\d+\.\d+\.\d+'
if ($readme -notmatch $pattern) {
    throw "Couldn't find the version in the README's status line."
}
$readme -replace $pattern, $version | Set-Content README.md -NoNewline

git add README.md pyproject.toml uv.lock
git commit -m "chore: release v$version"
git tag -a "v$version" -m "v$version"
git push --follow-tags