# Exploring the Lean proof in 3D

[**Proof anatomy**](Proof.html) · [**Timed surface**](../figures/ProofSurface.html) · [**Mathlib diagram**](../figures/foundations.svg)

GitHub displays the source of HTML files. Use **Download raw file** on a viewer and open the saved HTML in a modern browser. Alternatively, clone the repository and open both files locally. Each viewer embeds its data. The cross-link between viewers works when you keep the repository folders together. No local Lean installation is required for viewing.

## Proof anatomy

[![3D surface of declarations and Mathlib roots](../figures/declarations-55408-rh.png)](Proof.html)

Drag to rotate, scroll to zoom and click a dot to inspect it. Switch to **2D import map** to see paths from Main. Use **Grow** to reveal successive dependency distances. The [reading guide](../lean/GUIDE.md) explains the underlying mathematics.

| Control | Question it answers |
|---|---|
| Theorem menu and Locate Main | Which file contains the five results? |
| Slowest file | Which readable module took the longest in this timing snapshot? |
| Longest arm | Which visible dot has the largest underlying radius before the decorative ripple? |
| All local imports | What additional links appear beyond the shortest-path tree? |
| Selected neighborhood | Which files import the selection, and which files does it import? |
| Surface and Relief | What does the graph look like inside, and how does connectivity shape the skin? |

The layout follows one shortest path from Main to each dot. A subtree with more dots receives a larger patch of the sphere. Each dot adds **1 + min(100, uses + users)¹·⁷** to the patch. Three smoothing scales turn these weights into relief. A small sinusoidal ripple adds texture. A long arm indicates concentrated dependency weight. The role of the declarations at its tip must be checked individually. Length alone cannot identify a definition, a difficult proof or the final theorem.

The four edition choices are **file graphs**. Each dot is a module, each connection a local import. The readable edition also shows directly imported Mathlib modules in the selected file's details. Timing is attached to whole files.

## Declaration-level graph

The [extractor](Extract.lean) starts at the five terms in [Main](../lean/src/Main.lean), follows the constants mentioned in their types and values, and walks through local compiler auxiliaries. It stops at Mathlib declarations. These violet boundary dots represent foundations used directly by the local development. Their own prerequisites are omitted, as are Lean core and other external libraries. A virtual Main groups the five roots for traversal. The underlying mathematical dependency direction points from a result toward its prerequisites. A hidden auxiliary may connect two displayed declarations through several underlying references.

**Completed extraction.** The default view contains 25,686 local declarations and 29,722 Mathlib boundary declarations. The 2,866,354 distinct directed uses exclude the virtual Main node and its five selection links. They include references in types, proof terms, implicit arguments and typeclass instances. Library internals are deliberately excluded. The graph cannot be used as a count of minimal proof steps.

**Locate result** rotates to the selected declaration. **Mathlib root** locates the boundary declaration with the most users. At full depth and default relief the longest pre-ripple arm lands at `MulZeroClass.toMul` (2,548 users). Its neighbors also contribute to the same ridge. The five most distant sampled declarations in that layout all belong to Mathlib. These measurements depend on the placement rule, normalization and smoothing.

The original four file graphs remain accessible through the edition selector. The 3D camera can hide dots on the back. Turn off the surface or rotate the model. For the largest graphs, selected-neighborhood mode is less demanding than displaying millions of links at once.

To regenerate the file graphs, follow [the version-pinned instructions](../METHODS.md#5-regenerate-the-images). After building the readable edition, the following commands from the repository root add the declaration mode to an existing local graph export.

```sh
cd lean
GRH_GRAPH_OUTPUT=../visualization/declarations.jsonl lake env lean ../visualization/Extract.lean
cd ..
python3 visualization/declarations.py < visualization/declarations.jsonl
python3 visualization/enhance.py
```

## File-level comparisons

The following plots use whole files as dots. They answer a different question from the declaration-level pictures on the repository home page. Compare the reachable imports across editions here. In the readable file graph, seven Mathlib entry modules stand for package imports. In the declaration graph, 29,722 referenced Mathlib constants are exposed individually.

## Four views of the source

| Original submission | Readable GRH |
|---|---|
| ![Dense, finely textured surface of the original import graph](../figures/original.png) | ![Readable GRH with separated peaks](../figures/readable.png) |
| 175,187 modules · 753,261 imports | 803 modules · 1,733 imports |
| **Compact GRH** | **Community** |
| ![Compact edition with angular radial lobes](../figures/compact.png) | ![Community edition with broad folded ridges](../figures/community.png) |
| 794 modules · 1,398 imports | 806 reachable modules · 3,582 imports |

### How to read the four file graphs

| Mark | Meaning |
|---|---|
| Dot | One local Lean module, usually one file, reachable from `Main.lean`. A module can contain many definitions and theorems. |
| Edge | A direct import. If A contains `import B`, follow the connection from A to B. The line itself has no arrowhead. The viewer lists both directions. |
| Long or short line | The layout put two files far apart or close together. Both lines represent **one import step**. In the timed view only, the extra length above the straight chord encodes the importing file’s build time. No line measures proof difficulty. |
| Raised surface | Smoothed local connectivity, with an artistic ripple. The figures use independent scales. |

For example, [OneSidedBound](../lean/src/New/Reduction/OneSidedBound.lean) directly imports both [Statements](../lean/src/Statements.lean) and [MainInequality](../lean/src/New/Reduction/MainInequality.lean). These two edges can have very different lengths. The file positions come from how the branches are arranged. Rotating the 3D view changes the apparent lengths again, even though the imports stay fixed.

[How the figures were made](../METHODS.md) explains the rendering equations, graph modes, limitations and reproduction steps.

## Timed surface

[![Build-time relief over the readable module levels](../figures/Surface.png)](../figures/ProofSurface.html)

Read from the seven Mathlib entry points at the bottom to the five labels above Main. The ring layout keeps dependency levels fixed. **Timed view** changes relief and adds curvature to local edges using the importing module's measured duration. **Match original picture** restores the earlier geometry. The [method](../METHODS.md#build-time-relief) explains the normalization. The timings are specific to the recorded run.

The organism renderer follows the approach used in [Qvanta Group's Erdős visualization](https://github.com/Qvanta-BigDx-Group/Erdos/tree/main/visualization). The [project credits](../README.md#credit-and-provenance) identify the authors of each proof edition and the visual inspiration.
