# Blender Asset Rebuild Skill

For existing models, follow the [scoped revision workflow](skills/blender-asset-rebuild/references/revision-workflow.md). The baseline, protected areas, and cameras are locked; all applicable release gates still apply.

For venues and multi-zone environments, follow the [large-scene workflow](skills/blender-asset-rebuild/references/large-scenes.md) and compare registered landmarks with `review_layout.py`.

A reusable Agent Skill for building and reviewing editable Blender assets and scenes from reference evidence. Block out structure first, refine the components and their joints, and compare same-camera silhouettes and labeled material boundaries before releasing. The release gate requires every applicable stage to pass; a good average cannot outweigh a failing view.

- **Install in Codex:** `$skill-installer install https://github.com/yang0w0/blender-asset-rebuild-skill/tree/main/skills/blender-asset-rebuild`
- **Manual install:** copy `skills/blender-asset-rebuild/` into the project's or user's `.agents/skills/`. On other hosts, follow their Agent Skills installation instructions.
- **Entry point:** [SKILL.md](skills/blender-asset-rebuild/SKILL.md) (primarily in Chinese).
- **Try it:** install dependencies from `requirements-dev.txt`, then run `python examples/synthetic_seam.py --out demo-output`.
- **Versioning:** this is the upstream repository. It contains migrated skill-only history, no concert models or reference media. See [CHANGELOG](CHANGELOG.md), [ownership and license notes](LICENSE.md) and [contribution rules](CONTRIBUTING.md).

It is not an automated reconstruction, camera calibration, color matching or QA judgment system. Records and sample outputs never certify physical accuracy.
