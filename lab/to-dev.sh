# runner.go of the base branch, and only the end-to-end test: the other one calls a helper the base does not have
set -e
git checkout "$BASE" -- runner/runner.go
python3 - <<'P'
p='runner/scheme_fallback_test.go'; s=open(p).read()
open(p,'w').write(s[:s.index('\n// The port changes in either')])
P
