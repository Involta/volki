# Rebuilding Involta Volki 1.000

[По-русски](BUILD.ru.md)

These are editable sources reconstructed from the [published release](https://github.com/Involta/volki/tree/d50658726a711235d903dae3eb814723521b7a55). The original design history and intermediate masters are unknown. The six upright weights are independent.

## Reproduce the release

Run from the project root using Python 3.12 on Linux x86-64.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build.py --verify
```

The build reads no prebuilt fonts. It writes six TTFs and six WOFF2s under `build/`. Verification checks each against the SHA-256 digest of its published counterpart. Keep the pinned versions for identical OpenType packing and Brotli compression.

## Edit a static weight

Open the UFO 3 directory in a compatible editor. The default layer determines quadratic contours, widths and Unicode assignments. For empty glyphs, ru.involta.emptyLSB preserves a nonzero sidebearing if needed. Keep integer coordinates, the 4096-unit grid and decomposed outlines. The companion TTX supplies glyph order, global metrics, names and the full OpenType layout tables. Edit GPOS there for kerning. Preview the compiled font to see layout. Direct export from the UFO alone will omit the companion data.

Run `.venv/bin/python scripts/build.py` for a modified version. The verification flag checks the unmodified release only. Adding glyphs, components, feature files, additional weights or a variable axis requires extending this workflow.

Copyright (c) 2026, Involta. Distributed under the SIL Open Font License 1.1 in [OFL.txt](../OFL.txt).
