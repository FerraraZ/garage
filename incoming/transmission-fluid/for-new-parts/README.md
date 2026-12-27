# Transmission fluid job with Astra's 7b and 8b

**No changes needed.** The files in the folder above work as they are.

Tested: all 21 steps at phone size, with the live Astra set plus group 7b (transmission, plugs) and group 8b (oil pan, drain plug, washer). No rib, boss or pan edge hides a plug or its hole. Arrows and labels sit on the plugs. No text overflow. Pictures: `check.png`.

When you integrate:
- Keep the plugs from `model.patch` in our own set. The app takes arrow and label positions from that version, and they match the plug positions in 7b.
- 7b was not baked in this test, so the plug holes look pale. Bake the plugs in the later pass, as described in the README above.
- Contact pads for 7b and 8b changed. Codex lists them in `group8b/checks.txt` and in HANDOFF.md. I did not run the joint checks on 7b and 8b.
