# MES Example — Mounting Plate

A simple millimeter-based plate with a center opening, four mounting holes, and beveled vertical edges.

## Run

```bash
npx -y forma-3d eval --strict \
  --out mounting-plate.glb \
  --render mounting-plate.png \
  --draw mounting-plate.svg \
  mounting-plate.forma
```

The repository workflow builds Forma, evaluates this model with strict manifold checks, and generates PNG/SVG previews under `Images/Examples/mounting-plate/` after a successful run. The example is illustrative. Confirm fastener clearances, edge distances, material thickness, and manufacturing tolerances for the real application.
