---
title: "Decoding Windows CBS manifests"
description: "A two-part series on the Cobalt blog: reversing the DCM/PA30 delta format of Windows CBS manifests, and building a decoder that turns them back into plain XML for patch diffing."
tags: [windows, reverse-engineering, patch-diffing]
---

While patch diffing a Windows cumulative update for vulnerability research, I needed to read the
Component Based Servicing (CBS) manifests that ship with it. They turned out not to be plain XML:
they are delta-compressed against a dictionary that lives inside Windows, in a format I couldn't
find documented anywhere. So I reversed how Windows decodes them, and wrote it up in a two-part
series on the Cobalt blog.

## Part 1: Reversing the DCM/PA30 delta format

**[Decoding Windows CBS Manifests: Reversing the DCM/PA30 Delta Format](https://www.cobalt.io/blog/decoding-windows-cbs-manifests-reversing-the-dcm/pa30-delta-format)**
<br><span class="muted">Cobalt blog · June 8, 2026</span>

- How Windows updates deliver CBS components, and why their manifests are not plain XML.
- What existing tools (wcpex, delta_patch.py) do, and how they compare.
- Reversing the decompression pipeline in `wcp.dll`, stage by stage.
- The finding that the delta engine isn't the DLL you'd expect: `UpdateCompression.dll` versus
  `msdelta.dll`, and how they differ.

## Part 2: Building the decoder

**[Part 2: Decoding Windows CBS Manifests: Building the Decoder](https://www.cobalt.io/blog/part-2-decoding-windows-cbs-manifests-building-the-decoder)**
<br><span class="muted">Cobalt blog · July 9, 2026</span>

- The decode pipeline, end to end: from a DCM-wrapped manifest to plain XML, using the dictionary
  embedded in `wcp.dll`.
- A Python implementation that calls the Windows delta API through `ctypes`.
- Comparing `msdelta.dll` and `UpdateCompression.dll` as the delta engine.
- Handling CBS file names and paths, and what a working decoder enables for patch analysis.
