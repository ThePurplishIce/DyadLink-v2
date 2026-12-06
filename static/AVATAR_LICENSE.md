# Avatar assets

## `avatar.vrm`

- Model: "AvatarSample_E" (character name in file metadata: ビビ / Bibi)
- Author: VRoid Project (pixiv Inc.)
- Source: VRoid Studio CC0 sample models, mirrored at
  <https://opengameart.org/content/vroid-studio-cc0-models>
- License: CC0 1.0 (copyright waived) — commercial use, modification and
  redistribution allowed, credit unnecessary. Credit is given here anyway.
- Modification: textures were downscaled / re-encoded and the unused
  thumbnail replaced by a placeholder to reduce file size
  (`tools/optimize_vrm.py`, 17.9 MB -> 5.4 MB). Geometry, rig and
  expressions are unchanged.

## `avatar-vendor.js`

Bundle of `three` 0.180.0 (MIT) and `@pixiv/three-vrm` 3.5.5 (MIT), built
from `components/vision/vendor/` — see `avatar-vendor.js.LEGAL.txt` for the
bundled third-party license notices. Rebuild:

    cd components/vision/vendor
    npm install --save-exact esbuild@0.25.12
    npm install --save-exact
    npx esbuild entry.js --bundle --format=esm --minify --target=es2020 \
        --legal-comments=linked --outfile=../../../static/avatar-vendor.js
