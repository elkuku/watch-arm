# Watch and ring arm

A life-size, 3D-printed arm that reaches out of a broken hole in the wall and holds watches and rings. The hand comes off at the wrist, so closed watches slide on and off.

![The arm reaching out of a broken hole in the wall](guide-source/hero.png)

> **Not printed yet.** The design has only been checked on a computer, and the strength figures below are estimates. It is for watches and jewelry only: don't pull or hang on it. Have someone qualified check it before use.

## How it works

A key glued into the hand slides into the arm. Pull the hand straight out along the arm to take it off. The arm points upward, so the hand's weight is meant to keep it seated.

| Plate and rim on the wall | Arm on the post | Key glued into the hand |
|---|---|---|
| ![Plate and rim](guide-source/wall.png) | ![Arm without the hand](guide-source/nohand.png) | ![Hand with its key](guide-source/hand.png) |

**Watch size:** the wrist is 58 × 42 mm, about 158 mm around. A strap that stays closed must be at least that long inside. Measure your smallest one before printing the arm or hand.

## Print

Set up for an Anycubic Kobra S1 (250 × 250 × 250 mm bed, 0.4 mm nozzle). Everything is PLA and needs no supports. Keep the pieces the way up they load.

| Piece | Color | Filament | Walls | Infill | Layer | Placement |
|---|---|---|---|---|---|---|
| Key | Ivory | 409 g with arm and hand, plus brims | 4 | 50% | 0.2 mm | Lying flat |
| Arm | Ivory | see key | 5 | 35% | 0.2 mm | Wrist down, wide brim |
| Hand | Ivory | see key | 4 | 30% | 0.16 mm | Wrist down, wide brim |
| Plate | Dark brown or black | 222 g | 6 | 60% | 0.2 mm | Back face down |
| Rim | White or wall color | 93 g | 3 | 10% | 0.2 mm | Flat side down, centered, no brim |

- Print the key first and try it in the arm and hand before any glue.
- Check in the slicer that the walls and infill match this table. Some slicers ignore the settings in a 3MF, and the strength estimates depend on them.
- The rim is 226 × 218 mm, so it nearly fills the bed.

## Shopping list

- Matte PLA in ivory, dark brown or black, and white or your wall color
- 4 pan-head screws, 4 × 50 mm, with heads under 12 mm wide, and 4 wall plugs to suit the wall
- 1 pan-head wood screw, 5 × 50 mm, and 1 M5 washer, 15 mm wide
- Two-part epoxy, small pack

**Tools:** drill and a bit to suit the plugs, spirit level, pencil, fine sandpaper, and a screwdriver with a shaft at least 100 mm long and under 14 mm thick.

## Assembly

1. **Try the key in both parts,** before any glue. It fits one way round, by its big cut corner. If it sticks in the arm, sand the 34 mm end lightly.
2. **Set the plate into the rim** from the front until the backs are level. Sand any sharp print edges on the rim.
3. **Mark and drill the wall.** Hold both to the wall with the post leaning up and to the right. Mark the four holes, check for pipes and cables, then drill and push in the plugs.
4. **Screw the plate to the wall.** Put in all four screws before the arm, which gets in their way.
5. **Slide the arm onto the post** until it sits flat on the plate. It goes on one way round.
6. **Screw the arm on through the wrist.** Put the washer on the 5 × 50 mm screw, drop them down the hole in the wrist and turn until snug. Stop there, or the plastic thread can strip. Check it every few months.
7. **Glue the key into the hand.** Epoxy on the 28 mm end only. Push until it stops, with 34 mm sticking out. Wipe off any excess and let it cure fully.
8. **Slide the hand on, without glue.** Watches first, then the hand. Rings go on the fingers.

## Estimated strength

The target is 3 times what's needed.

| Load | Part | Estimate |
|---|---|---|
| 10 kg pull on the knuckles | Plate and post | 3.6 times |
| 1.5 kg left on for 1,000 hours | Plate and post | 4.7 times |
| 10 kg pull, or a tight arm screw | Arm (rougher estimate) | 3.1 to 3.3 times |

Not tested: wall plugs, the screw's grip in the plastic, knocks and heat. Try it with something inexpensive before a valuable watch.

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
