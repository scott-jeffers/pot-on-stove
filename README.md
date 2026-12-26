# pot-on-stove

Turn a dual-ring stove knob left or right? A phone-friendly page with heat-flow diagrams, graded claims and sources.

- Live page: https://scott-jeffers.github.io/pot-on-stove/
- Plain-text version for debating with Claude: [analysis.md](analysis.md)

To change it, edit `build/content.py` (claims and sources), `build/model.py` (heat model) or `build/build.py` (page), then run `python3 build/build.py`. That rewrites `site/index.html` and `analysis.md`. Merging to `main` publishes `site/`.
