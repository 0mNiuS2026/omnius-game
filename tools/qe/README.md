# Omnius PNG layer QE

Run this after exporting the aligned, transparent character layers from the approved master source:

```bash
python tools/qe/check_png_layers.py path/to/aligned_layers
```

The checker uses only Python's standard library. It validates PNG signatures and chunk CRCs, dimensions, alpha-capable PNG color types, matching canvas registration, and exact duplicate files.

It intentionally does **not** claim to detect bad masks, visual seams, incorrect depth order, or animation quality. Those still require a real rig/playblast review. Use `--allow-opaque` only for known opaque reference plates, not transparent character parts.
