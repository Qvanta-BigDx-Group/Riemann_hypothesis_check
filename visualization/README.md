# Exploring the Lean proof in 3D

[**Proof anatomy**](Proof.html) · [**Timed surface**](../figures/ProofSurface.html) · [**Mathlib diagram**](../figures/foundations.svg)

GitHub displays the source of HTML files. Use **Download raw file** on a viewer and open the saved HTML in a modern browser. Alternatively, clone the repository and open both files locally. Each viewer embeds its data. The cross-link between viewers works when you keep the repository folders together. No local Lean installation is required for viewing.

## Proof anatomy

[![Irregular 3D surface of the readable proof](../figures/Anatomy.png)](Proof.html)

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

**Status at this checkpoint:** the file graphs are available. Full declaration extraction is pending completion of Main. No sample graph is presented as the complete proof.

To regenerate the file graphs, follow [the version-pinned instructions](../METHODS.md#5-regenerate-the-images). After building the readable edition, the following commands from the repository root add the declaration mode to an existing local graph export.

```sh
cd lean
GRH_GRAPH_OUTPUT=../visualization/declarations.jsonl lake env lean ../visualization/Extract.lean
cd ..
python3 visualization/declarations.py visualization/declarations.jsonl
python3 visualization/enhance.py
```

## Timed surface

[![Build-time relief over the readable module levels](../figures/Surface.png)](../figures/ProofSurface.html)

Read from the seven Mathlib entry points at the bottom to the five labels above Main. The ring layout keeps dependency levels fixed. **Timed view** changes relief and adds curvature to local edges using the importing module's measured duration. **Match original picture** restores the earlier geometry. The [method](../METHODS.md#build-time-relief) explains the normalization. The timings are specific to the recorded run.

The organism renderer follows the approach used in [Qvanta Group's Erdős visualization](https://github.com/Qvanta-BigDx-Group/Erdos/tree/main/visualization). The [project credits](../README.md#credit-and-provenance) identify the authors of each proof edition and the visual inspiration.
