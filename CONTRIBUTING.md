# Contributing

1. For a bug, include the Blender/Python version and reproducible input (prefer synthetic data). Never post private photos or models in this public repository.
2. Keep common principles in the single Skill, and detailed workflows in `references/`. An example should not hard-code project names or subject-specific geometry rules.
3. Changes to checks should cover a passing case and a plausible failing case, e.g. duplicate source images, bad registration, unverified closures, or missing gate evidence.
4. Run the commands in the README. Note which checks are untested. Public release versions must be traceable to a commit.

Optional GitHub Actions configuration: copy `examples/github-actions/skill-qa.yml` into `.github/workflows/` if you have permission to manage workflows. The checks also run locally and this template is not active by default.
