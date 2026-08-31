# Writing a Third-Party Triton Backend

A self-paced, 14-chapter HTML course on building third-party backend plugins for the
[Triton compiler](https://github.com/triton-lang/triton) — fundamentals, the things to
keep in mind, and a step-by-step guide that borrows the best optimizations from the
NVIDIA and AMD backends and the best practices from real third-party plugins
(triton-shared, Intel XPU, triton-cpu, Ascend, and more).

**Read it at: https://rock42069.github.io/triton-plugin-course/**

## Structure

- **Part I — Fundamentals** (ch. 1–5): the block programming model, the compilation
  pipeline, just-enough MLIR, TritonGPU layouts, and the exact backend/driver contract.
- **Part II — Things to Keep in Mind** (ch. 6–10): guided readings of the NVIDIA and AMD
  backends, the shared infrastructure worth reusing, the runtime side, and surviving
  upstream churn.
- **Part III — Writing Your Plugin** (ch. 11–14): the third-party ecosystem, a
  step-by-step scaffold, an optimization playbook, and testing/shipping practices.

## Development

Chapter sources are HTML fragments in `src/`; `build.py` wraps them in the site shell
(sidebar, prev/next navigation) and writes `index.html` + `chapters/`.

```sh
python3 build.py
python3 -m http.server 8000
```

Facts were checked against triton-lang/triton @ `e37a48dc40` (Sept 2026). Triton moves
fast — treat exact pass names as a snapshot and the concepts as durable.
