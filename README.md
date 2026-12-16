# Lumbergh

![Original illustration of a retro office manager holding a coffee mug, beside the words “One cover sheet. No busywork.”](assets/lumbergh.svg)

One development skill for **building the right thing, verifying it, and getting the work onto `main`**. It brings engineering, interface design, visual judgment, and branch hygiene into one workflow without turning each change into four reviews.

[Install](#install) · [Use it](#use-it) · [Credits](#credits) · [Validation](#validation) · [License](#license)

## Install

```sh
mkdir -p ~/.agents/skills
git clone https://github.com/AxolDad/lumbergh.git ~/.agents/skills/lumbergh
```

This installs one skill for compatible agents that discover that directory. If you already have a local Lumbergh installation, keep it until you have compared it with the public version. The source skills are optional for the built-in workflow and can be used directly when installed; Lumbergh does not install or update them for you.

## Use it

> Use `$lumbergh` to make this flow easier on a phone. Keep the product’s identity, test the normal and failure paths, and prepare the change for review.

| Lens | What it contributes |
| --- | --- |
| **Engineering** | Start from the real problem. Reuse the existing path and build the smallest complete change. |
| **Usability** | Test the actual interaction, including mobile, accessibility, and what happens when it fails. |
| **Taste** | Keep the product’s identity. Make deliberate choices about layout, language, and what the page shows. |
| **Delivery** | Give the work an owner and a destination. Verify what reached the target before retiring a branch. |

Lumbergh considers all four lenses. A backend retry does not need a visual redesign, and a design critique does not authorize a rewrite. The workflow does not grant permission to merge, deploy, or prune a project.

Read the [skill](SKILL.md), [routing guide](references/routing.md), and [branch and release workflow](references/delivery.md).

## Credits

Lumbergh is an independent workflow by **AxolDad**. It credits and routes to these projects rather than bundling their implementations:

| Project | Creator and contribution |
| --- | --- |
| [Ponytail](https://github.com/DietrichGebert/ponytail) · [AxolDad fork](https://github.com/AxolDad/ponytail) | **Dietrich Gebert**, original Ponytail. The approach is also available with Karpathy-style engineering guidance in [Abdullah Hameed Khan’s combined skill](https://github.com/AbdullahHameedKhan/karpathy-ponytail-skills). |
| [Impeccable](https://github.com/pbakaus/impeccable) | **Paul Bakaus**. Impeccable started from [Anthropic’s frontend-design skill](https://github.com/anthropics/skills/tree/main/skills/frontend-design). |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | **Leonxlnx**, creator and maintainer of `design-taste-frontend`. |
| [AxolDad Prune](https://github.com/AxolDad/axoldad-prune) | **AxolDad**. Git integration evidence, recovery, and scoped cleanup. |

## Why Lumbergh?

Bill Lumbergh made the cover sheet more important than the work. This skill is named after him for doing the opposite.

<img src="https://upload.wikimedia.org/wikipedia/en/2/2e/Bill_Lumbergh_Office_Space.jpeg" alt="Gary Cole as Bill Lumbergh in Office Space" width="200" height="285">

*Gary Cole as Bill Lumbergh in Office Space (1999), written and directed by Mike Judge. [Still via Wikipedia](https://en.wikipedia.org/wiki/File:Bill_Lumbergh_Office_Space.jpeg); credited there to Mike Judge and/or 20th Century Studios. No affiliation implied.*

## Validation

```sh
python -B -m unittest discover -s tests -v
```

The package check covers the skill entry point, local references, credited links, and SVG. Independent workflow checks exercise mobile polish without a redesign, a backend-only change, and a squash-merged branch with later work. See [the test cases](references/validation.md).

## License

Lumbergh’s original skill, documentation, tests, and header illustration are released under the [MIT License](LICENSE). The *Office Space* still and credited upstream projects are not covered by this license.
