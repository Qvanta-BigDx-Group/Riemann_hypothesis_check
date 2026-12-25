# How we obtained the figures

The pictures are programmatic WebGL renders. No camera, video extraction or image generator was involved. The same pipeline produced all four PNGs.

## 1. Extract a directed graph

[map.py](visualization/map.py) walks each edition's `src` directory in sorted order. A file such as `New/Main.lean` becomes the module `New.Main`. The scanner removes comments, reads line-oriented import commands, handles public and meta imports and keeps distinct local targets in source order. An arrow from A to B means A imports B. External packages such as Mathlib are omitted. The challenge template is excluded because it supplies statements for comparison.

This is a text scanner, not a full Lean parser. Nested comments, strings or unusual import syntax can affect its counts. It does not inspect the elaborated proof terms. Importing a module makes declarations available even if the final theorem never uses them.

| Source | Scanned modules | All local edges | Reachable from Main | Reachable edges | Maximum shortest distance |
|---|---:|---:|---:|---:|---:|
| Original | 175,187 | 753,261 | 175,187 | 753,261 | 43 |
| Readable | 803 | 1,733 | 803 | 1,733 | 21 |
| Compact | 794 | 1,398 | 794 | 1,398 | 22 |
| Community | 818 | 3,602 | 806 | 3,582 | 16 |

The community cache covers 818 project modules. Twelve are outside the import closure of Main in this scan. This explains the smaller figure count.

## 2. Place the files

A breadth-first traversal begins at Main. The first route to each module determines its parent in a shortest-path tree. Other imports remain available in the full graph. For example, the readable Main imports New.Main, which imports New.Reduction.OneSidedBound. The original Main instead imports Statements and Supplements.Kernels.MainTheoremsAll.

Each branch receives a rectangular patch proportional to the number of modules in its subtree. We recursively split the longer dimension and place each file at the center of its patch. Longitude is 2πu and colatitude is arccos(2v − 1) for normalized coordinates (u,v). This puts related files near one another on a sphere. Import order can change the layout even when the set of connections is unchanged.

## 3. Calculate height and construct the mesh

The [renderer](visualization/body.js) bins reachable files on a 256 by 128 longitude–latitude grid. A file contributes a weight of 1 + min(100, d)^1.7, where d is its number of incoming plus outgoing local imports. Incoming counts include all scanned local users. Capping d limits the effect of highly reused files.

We apply two box blurs at radius 2, two further passes at radius 5 and two more at radius 13. Each scale is divided by its own maximum and raised to the power 0.72. We combine fine, medium and broad fields with weights 0.38, 0.42 and 0.35 and taper near the poles. At the default relief of 0.95 the base radius is

```text
radius = 0.96 + 0.95 × (combined field − 0.23) × 1.72
```

A deterministic sinusoidal ripple and mild axis scaling give the surface its organic appearance. They are artistic choices. Each grid cell becomes two triangles, for 65,536 triangles. Finite differences between adjacent vertices give the surface normals used for shading.

## 4. Render and interpret

The WebGL shaders use a dark blue to turquoise gradient, directional light, highlights and rim lighting. The camera starts at yaw 1.45 and pitch −0.2 radians. Chromium renders a 1200 × 1000 viewport with the controls hidden. Each PNG shows the shortest-path overlay and the opaque surface, which hides many internal edges. In the interactive view choose **All local imports** and clear **Surface** to inspect them. **Grow** reveals increasing import distance, not a timeline of how the authors worked.

The original places many files into nearly every region of the grid, producing a fine texture. The smaller graphs leave more empty cells between concentrations, so individual peaks stand out. Each edition is normalized independently. A taller peak in one figure need not represent more imports than a shorter peak in another. The figures show how the source was organized. They cannot establish a proof's validity or identify which lemmas are logically essential.

## 5. Regenerate the images

From this repository's root, with Git, Python 3.11+ and Chromium installed, run the following in a fresh workspace. Only public HTTPS origins are used.

```sh
cd visualization
mkdir -p sources
git clone https://github.com/homeowmorphism/riemann-hypothesis-original.git sources/riemann-hypothesis-original
git -C sources/riemann-hypothesis-original checkout --detach dfb571ff830b527224f1af09b00c7cccfc3b7ab3
git clone https://github.com/lsernau/grh-lean.git sources/grh-lean
git -C sources/grh-lean checkout --detach 72fead102f663d5c7a407964a13dc0cf9d977207
git clone https://github.com/leanprover-community/riemann-hypothesis.git sources/riemann-hypothesis
git -C sources/riemann-hypothesis checkout --detach cd181234705059a5719c24808d66945e79a23cab
python3 map.py
python3 render.py chromium
```

Open the generated `Proof.html` locally for the interactive version. The renderer accepts a Chromium-compatible executable as its argument. WebGL 2 must be available. Browser versions, graphics drivers and antialiasing can change pixels. Check graph counts before comparing images. No Lean compilation is needed to reproduce the figures.
