partdown 2
part "Hand" {
  material "PLA"
  color "#e6dfd2"
  made by print(walls: 4, infill: 30, layer: 0.16)
  use arm = part("arm.part")
  use key = part("wrist_key.part")

  let w = arm.wrist_w
  let t = arm.wrist_t

  // Palm, thumb and fingers of a right hand, fingertips up, back of the hand toward -Y.
  form = sculpt([
    // wrist into palm
    limb([[0, 0, -14], [0, 0, 0], [0, 0.5, 14], [-1, 2, 34], [-1, 3, 56], [0, 3, 72], [0.5, 3, 84]], d: [[w, t, 4], [w, t, 4], [w + 3, t - 2, 4], [70, 36, 4], [76, 33, 4], [78, 28, 4], [73, 20, 4]]),
    // ball of the thumb and heel of the little finger
    limb([[-14, 9, 20], [-24, 11, 38], [-31, 10, 54]], d: [[26, 24, 24], [32, 27, 30], [25, 22, 24]], blend: 10),
    limb([[22, 8, 20], [27, 7, 42], [28, 5, 66]], d: [[20, 24, 22], [20, 26, 24], [18, 22, 20]], blend: 10),
    // thumb
    limb([[-27, 8, 40], [-41, 9, 61], [-49, 7.5, 77], [-55, 6, 91], [-59.5, 4.5, 102], [-62, 3, 111]], d: [[26, 24, 24], [21.5, 21, 21], [18, 18.5, 18], [18.5, 18.5, 18], [16, 17.5, 16], [11, 12.5, 11]], blend: 8),
    // web between thumb and index
    limb([[-33, 5, 58], [-34, 3, 70]], d: [[16, 14, 18], [10, 11, 12]], blend: 9),
    // bones of the back of the hand, running into the knuckles
    limb([[-12, -3, 34], [-22, -3.5, 62], [-28.5, -3, 86]], d: [[17, 24, 20], [18, 23, 20], [20, 22, 21]], blend: 10),
    limb([[-3, -4, 34], [-7, -4.5, 64], [-9.5, -4, 90]], d: [[17, 24, 20], [18, 23, 20], [20, 22, 21]], blend: 10),
    limb([[6, -3, 34], [9, -3.5, 62], [10.5, -3, 87]], d: [[16, 24, 20], [17, 22, 20], [19, 21, 20]], blend: 10),
    limb([[14, -2, 34], [22, -1.5, 58], [28, 0, 80]], d: [[15, 22, 20], [16, 21, 20], [17, 19, 18]], blend: 10),
    // pads under the fingers
    limb([[-26, 6, 86], [-8, 7.5, 92], [11, 8, 88], [27, 8, 79]], d: [[18, 13, 20], [20, 13, 20], [19, 13, 20], [17, 13, 18]], blend: 8),
@FINGERS@
    // knuckles
    raise(ball([-28, -15, 84], d: [20, 14, 24]), by: 1.2, blend: 12),
    raise(ball([-9.5, -17, 88], d: [20, 14, 24]), by: 1.5, blend: 12),
    raise(ball([10, -15, 85], d: [18, 14, 22]), by: 1.2, blend: 12),
    raise(ball([27.5, -11, 78], d: [16, 14, 20]), by: 1, blend: 12),
    // tendons, fanning out from the wrist
    raise(limb([[-12, -17, 32], [-18, -16, 50], [-25, -15, 72]], d: [0.8, 3.4, 3]), by: 0.43, blend: 8),
    raise(limb([[-3, -18, 30], [-6, -17, 52], [-9, -16, 76]], d: [0.8, 3.4, 3]), by: 0.50, blend: 8),
    raise(limb([[5, -17, 32], [8, -16, 52], [10, -15, 73]], d: [0.8, 3.2, 3]), by: 0.43, blend: 8),
    raise(limb([[13, -15, 32], [19, -14, 50], [26, -12, 66]], d: [0.8, 3, 2.6]), by: 0.37, blend: 8),
    // veins
    raise(limb([[-2, -19, 24], [3, -17, 38], [0, -16, 52], [-8, -16, 63], [-17, -15, 74]], d: [0.4, 1.8, 2, 1.6, 0.4]), by: 0.34, blend: 5),
    raise(limb([[3, -17, 40], [10, -16, 51], [12, -15, 61], [19, -13, 73]], d: [0.6, 1.8, 1.6, 0.4]), by: 0.31, blend: 5),
    raise(limb([[-14, -17, 22], [-22, -14, 42], [-25, -13, 56], [-21, -14, 70]], d: [0.4, 1.8, 1.6, 0.4]), by: 0.28, blend: 5),
    // palm lines
    raise(limb([[-24, 17, 74], [-10, 21, 64], [-6, 23, 44], [-8, 22, 22]], d: [2, 3, 3, 1.4]), by: -0.5, blend: 3),
    raise(limb([[-28, 15, 72], [-6, 19, 70], [14, 20, 58], [28, 20, 48]], d: [2, 3, 3, 1.4]), by: -0.45, blend: 3),
    raise(limb([[34, 14, 72], [14, 18, 74], [-4, 17, 82], [-16, 14, 90]], d: [1.4, 3, 3, 2]), by: -0.45, blend: 3),
    // thumb nail: the thumb is seen from its side, so its nail faces up and to the front
    raise(ball([-65.6, -0.6, 109.5], d: [7, 13, 15.5], turn: [0, -16 deg, 38 deg]), by: -0.55, blend: 0.8),
    raise(ball([-65.6, -0.6, 109.5], d: [7, 11.2, 13.8], turn: [0, -16 deg, 38 deg]), by: 0.6, blend: 0.5),
    raise(limb([[-62, 1, 88], [-60.5, -2.5, 89.5], [-57, -4.5, 90.5]], d: [0.8, 1.5, 0.8]), by: -0.45, blend: 0.9),
    raise(limb([[-63, 1, 91], [-61, -2.5, 92.5], [-57.5, -4.5, 93.5]], d: [0.8, 1.5, 0.8]), by: -0.45, blend: 0.9),
@DETAIL@
  ], blend: 6, detail: 0.5)

  // Flat seam that meets the arm, and the foot it prints on
  seam = cut(below: xy(0))

  // The key's outline, with g more room on each side; e shrinks it for the pointed roof
  let key_outline = formula(g, e, is: polygon([
    [-key.width / 2 - g + e + (7 - 6.5 * e / 8), -key.thick / 2 - g + e], [key.width / 2 + g - e - (2.5 - 2 * e / 8), -key.thick / 2 - g + e],
    [key.width / 2 + g - e, -key.thick / 2 - g + e + (2.5 - 2 * e / 8)], [key.width / 2 + g - e, key.thick / 2 + g - e - (2.5 - 2 * e / 8)],
    [key.width / 2 + g - e - (2.5 - 2 * e / 8), key.thick / 2 + g - e], [-key.width / 2 - g + e + (2.5 - 2 * e / 8), key.thick / 2 + g - e],
    [-key.width / 2 - g + e, key.thick / 2 + g - e - (2.5 - 2 * e / 8)], [-key.width / 2 - g + e, -key.thick / 2 - g + e + (7 - 6.5 * e / 8)]]))

  // The key's bevelled end lands on the corners of the pocket's sloped roof, which stops it at in_hand
  let stop_z = key.in_hand - (key.bevel + 1.414 * key.glue_gap) / 1.24

  // Pocket for the glued key, with a pointed roof that prints without support
  sketch pocket_low on xy(-1) { outline = key_outline(key.glue_gap, 0) }
  sketch pocket_high on xy(stop_z) { outline = key_outline(key.glue_gap, 0) }
  sketch pocket_peak on xy(stop_z + 8) { outline = key_outline(key.glue_gap, 8) }
  pocket = cut(loft: [pocket_low, pocket_high])
  pocket_roof = cut(loft: [pocket_high, pocket_peak])

  frame print_bed = place(seam.floor, at: [0, 0])
  frame wrist = place(origin: [0, 0, 0], z: [0, 0, -1], x: [1, 0, 0])
}
