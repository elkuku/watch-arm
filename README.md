# Watch and ring arm

A life-size, 3D-printed arm that reaches out of a broken hole in the wall and holds watches and rings. The hand comes off at the wrist, so closed watches slide on and off.

![The arm reaching out of a broken hole in the wall](guide-source/hero.png)

> **Not printed yet.** The design has only been checked on a computer, and the strength figures below are estimates. It is for watches and jewelry only: don't pull or hang on it. Have someone qualified check it before use.

## How it works

The arm is glued to the plate for good, and four screws hold the plate to the wall. The broken rim hooks over the plate last, without glue, and hides the screws. A key glued into the hand slides into the arm. Pull the hand straight out along the arm to take it off. The arm points upward, so the hand's weight is meant to keep it seated.

| Arm and plate, with all four screws reachable | Rim hooked on, hiding the screws | Key glued into the hand |
|---|---|---|
| ![Front view of the plate with its four screw tabs clear of the arm](guide-source/front.png) | ![Front view with the rim covering the screws](guide-source/rim.png) | ![Hand with its key](guide-source/hand.png) |

**Watch size:** the wrist is 58 × 42 mm, about 158 mm around. A strap that stays closed must be at least that long inside. Measure your smallest one before printing the arm or hand.

## Print

Set up for an Anycubic Kobra S1 (250 × 250 × 250 mm bed, 0.4 mm nozzle). Everything is PLA and needs no supports. Keep the pieces the way up they load.

| Piece | Color | Filament | Walls | Infill | Layer | Placement |
|---|---|---|---|---|---|---|
| Key | Ivory | 421 g with arm and hand, plus brims | 4 | 50% | 0.2 mm | Lying flat |
| Arm | Ivory | see key | 5 | 35% | 0.2 mm | Wrist down, wide brim |
| Hand | Ivory | see key | 4 | 30% | 0.16 mm | Wrist down, wide brim |
| Plate | Dark brown or black | 229 g | 6 | 60% | 0.2 mm | Back face down |
| Rim | White or wall color | 98 g | 3 | 10% | 0.2 mm | Flat side down, centered, no brim |

- Print the key first and try it in the arm and hand before any glue.
- The plate, rim and arm have changed since the first version. Don't mix them with older prints of any of the three. The post and the hollow in the arm are made to match.
- Check in the slicer that the walls and infill match this table. Some slicers ignore the settings in a 3MF, and the strength estimates depend on them.
- The rim is 224 × 223 mm, so it nearly fills the bed. The slots in its back print as bridges of up to 33 mm.

## Shopping list

- Matte PLA in ivory, dark brown or black, and white or your wall color
- 4 pan-head screws, 4 × 50 mm, with heads under 12 mm wide, and 4 wall plugs to suit the wall
- Two-part epoxy, small pack, slow setting (30 minutes or more), for the arm and the key

**Tools:** drill and a bit to suit the plugs, spirit level, long thin pencil, coarse and fine sandpaper, a straight screwdriver with a shaft at least 100 mm long to reach past the arm, and books or a box to prop the arm while the glue cures.

## Assembly

1. **Try everything without glue.** Slide the arm onto the post, with the flat side of its hole against the flat side of the post. It goes on only one way and should sit flat on the plate. Then try the key in the hand and arm, by its big cut corner. If anything sticks, sand it lightly.
2. **Glue the arm to the plate.** Roughen the post, the inside of the arm and both flat faces with coarse sandpaper, and wipe off the dust. Spread a thin coat of epoxy on the post and the plate around it. Go light at the post's tip, so glue doesn't block the 4 mm air hole. Line up the two flat sides, press the arm down until it sits flat, and wipe off the excess. Keep glue out of the key's socket. This joint is permanent.
3. **Prop it up and let it cure.** Lay the plate flat and prop the arm so it can't tip or lift. Leave it for the full cure time on the pack, often a day.
4. **Mark and drill the wall.** Leave the hand and rim off. Hold the plate to the wall with the arm leaning up and to the right, and the tab with the sloping end at the top. Mark through the four holes, check for pipes and cables, then drill and push in the plugs.
5. **Screw it to the wall.** All four screws can be reached straight from the front, past the arm. Their heads must sit below the face of the plate, or the rim won't go on.
6. **Hang the rim over the screws.** Sand any sharp print edges first. With the hand off, pass the rim over the arm, top edge up. Tilt its bottom about 4 cm away from the wall, hook its top slot over the plate's top tab, then swing the bottom in flat. No glue. To reach the screws again, swing the bottom out first, then lift.
7. **Glue the key into the hand.** Epoxy on the 28 mm end only. Push until it stops, with 34 mm sticking out. Wipe off any excess and let it cure fully.
8. **Slide the hand on, without glue.** Watches first, then the hand. Rings go on the fingers.

## Estimated strength

**The current version hasn't been tested.** These figures are from the one before, whose post was fully round. The post now has a flat side, so it is slightly slimmer. The target was 3 times what's needed.

| Load | Part | Estimate |
|---|---|---|
| 10 kg pull on the knuckles | Plate and post | 3.2 times |
| 1.5 kg left on for 1,000 hours | Plate and post | 4.2 times |

The arm itself was not retested after the change to glue. The earlier screwed-on arm came out at about 3.3 times in a rough check, but the new one is thinner beside the post (6 mm at its thinnest), so it may be a little weaker there. The glue joint is only a hand estimate: about 0.5 MPa under the 10 kg pull, which is low for epoxy on roughened PLA.

In that pull the top wall screw takes about 18 kg, mostly straight out of the wall, so choose good plugs. Not tested: the rim's hook, wall plugs, knocks and heat. Try it with something inexpensive before a valuable watch.

## Files

| File | Contents |
|---|---|
| [`watch-arm-guide.pdf`](watch-arm-guide.pdf) | Printable version of this guide |
| [`watch-arm-kobra-s1-plate-1.3mf`](watch-arm-kobra-s1-plate-1.3mf) | Plate, with print settings |
| [`watch-arm-kobra-s1-plate-2.3mf`](watch-arm-kobra-s1-plate-2.3mf) | Rim, with print settings |
| [`watch-arm-kobra-s1-plate-3.3mf`](watch-arm-kobra-s1-plate-3.3mf) | Arm, hand and key, with print settings |
| `plate.stl`, `rim.stl`, `arm.stl`, `hand.stl`, `key.stl` | One piece each, without settings |
| [`design/`](design) | Editable source in Partdown, the text CAD format of Claude's 3D Builds |
| [`design/scripts/`](design/scripts) | `gen.py` writes the hand, and `rim.py` the plate and rim. Run them from inside that folder |
| [`guide-source/`](guide-source) | HTML and pictures behind the PDF |
| [`reference/`](reference) | The photo the arm is modeled on |
