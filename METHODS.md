# How we obtained the figures

The four edition pictures are programmatic WebGL renders. No camera, video extraction or image generator was involved. The same pipeline produced all four PNGs.

## Declaration mode

[Proof anatomy](visualization/Proof.html) also includes a fifth, default dataset extracted from the readable edition by [Extract.lean](visualization/Extract.lean). See the [viewer guide](visualization/README.md) for its scope and regeneration commands. The file-mode definitions below apply to the four edition views. In declaration mode replace files with constants and imports with uses in types and terms. Mathlib constants are retained as terminals. We seed the traversal with a virtual Main connected to the five exported theorems. The weight of the virtual entry and its connections affects layout, but we exclude it from published declaration and edge counts.

### Recreate the three README views

After [extracting the declarations](visualization/README.md#declaration-level-graph), run `python3 visualization/render_declarations.py chromium` from the repository root. Each 1280 × 900 render uses the same Proof.html with a different selection. The RH, longest arm and Mathlib root presets rotate the same graph. No weights change. The four file-level images in the [comparison gallery](visualization/README.md#file-level-comparisons) use different datasets.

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

### Why edges have different lengths

Graph distance counts imports. The readable edition has the path `Main → New.Main → New.Reduction.OneSidedBound`. Its length is two steps regardless of where the dots appear. From there, five more files are each one direct step away. Select **Why are some edges longer? → Explore five direct imports** in the generated viewer to inspect them.

In 2D, the radius is proportional to the square root of the shortest distance from Main. Angular position comes from the share of the circle allocated to the branch. For two dots at radii r and s with angular separation θ, the drawn distance is √(r² + s² − 2rs cos θ). Two dots on neighboring rings can therefore be far apart when their branches face opposite directions.

In 3D, each edge is a straight chord between two points on a deformed sphere. A chord may pass through the interior and disappear behind the opaque surface. Turn off **Surface** to see it. Looking along a chord makes it appear short. Looking across the same chord makes it appear longer. Changing **Relief** moves the endpoints too. None of these choices changes the source imports. Line crossings are not extra modules.

The figures show the shortest-path tree. For example, the readable tree has 802 parent edges for 803 modules. **All local imports** adds the other 931 connections, giving 1,733 directed imports. A file shared by many branches can have long links to several of them even when its source is short.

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

Open the generated `Proof.html` locally for the interactive version. The renderer takes a browser name such as `chromium` or `google-chrome` and looks for it in the usual install locations and on your `PATH`. WebGL 2 must be available. Browser versions, graphics drivers and antialiasing can change pixels. Check graph counts before comparing images. No Lean compilation is needed to reproduce the figures.

## Bottom-up diagram

Run `python3 visualization/layers.py` from the repository root. The script reads the bundled readable source and writes [foundations.svg](figures/foundations.svg). It adds the nine direct imports of seven distinct Mathlib modules to the 1,733 local edges. It treats these seven entry points as level zero without expanding their internals. Every local file receives one plus the maximum level of its direct imports. Main reaches level 54. The 21 steps in the table above measure maximum **shortest** distance from Main within the local graph. The two counts answer different questions.

Files in a row are ordered by the average horizontal position of their prerequisites. This is a visual convention. The full Mathlib names are available in the SVG circle titles. Gold spokes label the five results declared in Main. The graph records module imports and does not claim that each imported lemma is used by each result.

## Three-dimensional view by dependency level

The same `python3 visualization/layers.py` command embeds the readable graph in [ProofSurface.html](figures/ProofSurface.html) using [surface.html](visualization/surface.html). The screenshot shows the initial view at 1150 × 840. Level zero is the Mathlib boundary. Local files at each of the next 54 levels are ordered by the circular mean of their dependencies’ angles, then evenly spaced around a ring. The envelope widens with the smoothed number of files on nearby levels. A smaller angular adjustment uses the number of incoming and outgoing local imports. The surface tapers at its ends for legibility. Its regularity is a consequence of the ring layout.

In this diagram the RH label points to Main at the top. In the branch-based figure, Main is the root of the traversal and the five results share a single file dot. Neither rendering expands the individual proof terms into a declaration graph. The result labels refer to the declarations in [Main](lean/src/Main.lean).

## Build-time relief

The viewer reads [recorded times](verification/timings.json) embedded by `python3 visualization/layers.py`. The numbers come from Lake's completed module messages. We keep module names, elapsed seconds and a run number. The same timing snapshot and code reproduce the geometry. Running Lean again on another computer can produce a different shape.

For a module with elapsed time t seconds, define w = log(1 + t) / log(1 + maximum observed seconds). Each local edge from that module gets a target length equal to its straight 3D chord plus 0.18w in model units. A binary search fits a curved line of twelve segments to that length. When you rotate the model, its apparent length changes with projection. The importing module supplies the timing for all its outgoing edges because Lake does not time individual imports. The external Mathlib connections and gold theorem labels are unweighted.

Dependency levels and angular order remain fixed. Timed relief adds a bounded radial offset based on a local weighted average of w minus its median. Unmeasured modules contribute no timing and their edges stay straight. Turning off timing restores the connectivity-only geometry. The colors and durations do not rank mathematical difficulty. The recorded times also reflect parallelism, caching, system load and memory pressure.

## Critical-line figure

[critical_line.py](visualization/critical_line.py) evaluates the magnitude of the zeta function using 110 terms of the Euler transformation of the alternating Dirichlet eta series, divided by the factor 1 − 2^(1−s). We sample at intervals of 0.025 and include the five stated approximate zero heights explicitly. The residual magnitudes at those five inputs are below 10⁻¹¹ in the numerical calculation. These floating-point examples do not certify that any interval contains a zero or establish RH. Regenerate with `python3 visualization/critical_line.py` followed by `rsvg-convert -w 920 figures/critical-line.svg -o figures/critical-line.png`.
