# Assembly coach — Reachy Mini (Wireless)

Use this when the user is building the robot. It follows the official 51-step guide and adds checkpoints at the places where mistakes are expensive to undo.

Official sources (always offer these; they have the pictures):

- Interactive guide: https://huggingface.co/spaces/pollen-robotics/Reachy_Mini_Assembly_Guide
- Official video (timestamps below refer to it): https://www.youtube.com/watch?v=WeKKdnuXca4
- Lite version guide: https://huggingface.co/spaces/pollen-robotics/Reachy_Mini_LITE_Assembly_Guide

This file covers the Wireless build. The Lite has no battery, power board or Raspberry Pi, so its early steps differ; send Lite builders to the Lite guide and use the motor, cable-routing and head sections here as general advice only.

## How to coach

- Ask which step number they are on, then give one step at a time. Do not dump the whole list.
- You cannot see the robot. When orientation matters, ask for a photo if the app supports images, and compare it with the official step picture.
- Never guess a part or port. If the user's description does not match a step below, say so and point them to the picture for that step.
- At each **CHECKPOINT**, stop and have the user confirm before moving on.

## Before starting

- Time: plan 2 to 3 hours. First-timers report anywhere from 1.5 to 4 hours.
- Tools: everything needed is in the box (a screwdriver and a small wrench).
- Unpack everything first. Several parts arrive pre-assembled or nested inside other parts, which is the usual reason a part looks "missing".
- Having 2 cables and a few screws left over at the end is normal. They are spares.
- **Photograph the label under the base before you start.** The last 5 digits of the serial number (SN) are the PIN the phone app asks for during setup.
- The battery ships charged. Until the final step, the power button must stay off with **no green light** showing. Plugging or unplugging internal cables with power on can damage motors and boards.
- Sort parts first. Screws used: about 41 of the small 2.5x8 mm, 12 of M3x18 mm, 6 M3 nuts, 2 of M3x8 mm. Motor cables come in four lengths: 40, 100, 200 and 300 mm, plus one red/black power cable. Lay the cables out by length so you can grab the right one.

## Labels you will meet

| Label | Meaning |
|---|---|
| Motors 1 to 6 | The six head ("Stewart platform") motors. Each has a numbered slot in the body. |
| F | Foot/base motor that rotates the body. |
| R, L | Right and left antenna motors. |
| Power Board ports A, B, C, D, BAT | In the foot. A = power cable, B and C = 200 mm motor cables, D = 100 mm motor cable, BAT = battery. |
| Head PCB ports E, F, G, H, J, K, SPK, FAN | In the head. E = antenna motors, F = 300 mm cable from base, G = power, H = USB extension, J = camera ribbon, K = microphone ribbon. |
| SW1 | Small switch on the head PCB. Must be on **DEBUG** for normal use. DOWNLOAD is only for reflashing. |

Software motor IDs, for later troubleshooting: 10 = base (F), 11 to 16 = motors 1 to 6, 17 = right antenna, 18 = left antenna.

## Steps

Video timestamp in brackets.

### Foot and power (steps 1 to 11)

1. [00:14] Lift out the Tricap (the three-armed piece with the speaker attached) and motors 1 to 6 from the lower body. Set them aside.
2. [00:45] Stick the 5 foot pads under the foot.
3. [01:30] Slide the protective sleeve onto the USB extension cable.
4. [02:51] Fix the USB extension cable with 2 M3x8 screws. Route it around the circle and out exactly as pictured.
5. [03:23] Insert the power board: longest tab on the right, push button sticking out. Make sure the sleeve sits between the USB cable and the board so the wire cannot rub.
6. [03:39] Fix the power board with 4 small screws.
7. [04:30] Peel the battery adhesive, press that side against the power board, and plug the battery into **BAT**.
8. [05:23] Plug into the power board: power cable (red/black) to **A**, a 200 mm cable to **B**, a 200 mm cable to **C**, the 100 mm cable to **D**.
   - **CHECKPOINT:** connectors are keyed and go in one way. If one needs force, it is upside down. Each should sit fully home.
9. [06:27] Feed the 100 mm cable through its guide hole, line up the arrows on the power board with the arrows on the bottom assembly, press gently together.
10. [07:34] Flip it over and fasten from underneath with 3 small screws.
11. [08:31] Connect the 100 mm cable to the foot motor, and plug one 300 mm cable into the foot motor's other socket.
    - **CHECKPOINT:** button off, no green light.

### Head motors (steps 12 to 18)

12. [09:15] Screw the 6 link rods onto the 6 motor arms, each with an M3x18 screw and M3 nut. Start the thread by hand, then tighten with the screwdriver and wrench.
    - **The screw goes in through the spherical (ball) side of the rod.** This is the single most common assembly error; check all six.
    - Tighten until firm. These are small screws into small parts; do not crank them.
13. [12:57] Connect motor 1 to motor 2 with a 40 mm cable.
14. [13:23] Connect motor 2 to motor 3 with a 200 mm cable.
15. [13:45] Connect motor 4 to motor 5 with a 200 mm cable. Motors 3 and 4 are **not** connected to each other. That is correct.
16. [14:05] Connect motor 5 to motor 6 with a 40 mm cable.
17. [14:31] Seat all six motors in the bottom assembly, each in the slot with its own number.
    - **CHECKPOINT:** read the number on every motor against the number on its slot. A motor in the wrong slot looks fine now and causes "Overload" errors and red blinking at first power-on, and fixing it later means opening the robot back up.
18. [16:13] Clip the motor cables into their guides, one cable at a time.

### Tricap and cable routing (steps 19 to 24)

19. [18:56] Rest the Tricap on the motors with its numbers matching. Do not screw it yet.
20. [19:37] Bring the two 200 mm cables from the power board up through the **C** and **B** holes of the Tricap.
21. [20:23] Plug those two 200 mm cables into motors 3 and 4. Either cable can go to either motor. Lift a motor slightly if it helps. (The official step title says "Connect Motor 3 to 4", which is misleading: each connects to the power board.)
22. [21:06] Route the USB cable first, then the power cable and the 300 mm cable, through the **A** and **B** holes. The speaker cable goes through **B** only.
23. [23:28] **CHECKPOINT:** rotate the base by hand from one end stop to the other. Nothing should snag or pull tight. Fix it now if it does.
24. [23:53] Screw the Tricap down with 6 small screws.

### Head base and head PCB (steps 25 to 32)

25. [25:44] Screw the bottom head onto the six link rods with 6 M3x18 screws. Arrows aligned, and rod numbers matching slot numbers (motor 1 to slot 1, and so on).
26. [28:58] Feed the USB, power, speaker and 300 mm cables up through the hole in the bottom head. **Cables must not wrap around any link rod.**
27. [30:07] Pass the fan cable and the Wi-Fi antenna lead through the hole in the head PCB.
28. [30:14] Reference only, normally done at the factory: the camera ribbon sits in port **J** with contacts facing **up**. Just confirm it is seated and the latch is closed.
29. [30:47] Feed the USB, power, 300 mm and speaker cables through the hole in the head PCB.
30. [31:48] Screw the head PCB with 4 small screws, using only the four holes the picture marks in green.
    - **CHECKPOINT:** find switch **SW1** on the head PCB and confirm it is on **DEBUG**. If it gets knocked to DOWNLOAD, the robot never boots and its Wi-Fi hotspot never appears.
31. [33:00] Place the top shell with its back toward motors 3 and 4. Do not pinch cables.
32. [34:00] Flip the body and fasten the shell from below with 4 small screws.

### Eyes and antennas (steps 33 to 39)

33. [35:32] Put the big and small lens into the glasses holder, convex (bulging) side down.
34. [35:43] Push each fisheye lens into its cap from the hollow side.
35. [36:07] Snap the lens caps into the glasses holder until they click, lining up the three small rectangles.
36. [36:52] Screw the glasses assembly to the front head shell with 4 small screws.
37. [37:53] Fit the cases onto the two antenna motors: **R** to **R**, **L** to **L**, circular marks aligned.
38. [38:24] Screw the antenna motors into the back head shell (which is also marked R and L) with 6 small screws.
39. [39:41] Join the right and left antenna motors with a 100 mm cable. Plug a 40 mm cable into the right motor's free socket.

### Closing the head (steps 40 to 50)

40. [40:22] Slide the back head assembly onto the body. Do not pinch cables.
41. [40:45] Fasten with 2 small screws.
42. [41:45] **Lift the head to its highest position**, then pass the USB cable through the cable holder and screw the holder down with 2 small screws.
    - This sets how much USB cable can travel with the head. Too little slack below and the head cannot move freely, so the motors strain and overheat.
43. [42:20] Plug in on the head PCB: speaker to **SPK**, the 40 mm antenna cable to **E**, the 300 mm cable from the base to **F**, the fan to **FAN**.
44. [42:53] Confirm the power button is off. Then power cable to **G**, USB extension to **H**.
45. [43:28] Peel and stick the Wi-Fi antenna onto the inside of the back head shell.
46. [44:08] Slide the top head assembly (it carries the microphone board) onto the back head.
47. [44:33] Microphone ribbon into port **K**: lift the latch gently, insert the ribbon **blue side up** (on an all-black ribbon, the side printed "Main Board" faces up), close the latch.
48. [44:52] Camera ribbon into the camera on the front head: open the black latch, insert with contacts facing **down**, close both sides of the latch.
    - Per the assembly guide, the two ends of the camera ribbon face opposite ways: contacts up at the PCB, contacts down at the camera. Go by the official picture for steps 28 and 48; another official page words this differently.
    - **CHECKPOINT:** both ribbons are straight, fully inserted and latched. A reversed or half-seated ribbon gives a dead microphone or an undetected camera, and an undetected camera stops every app from starting.
49. [45:16] Fix the front head with 4 small screws.
50. [46:25] Fit the two antennas with 2 small screws.

### Power on (step 51)

51. [47:08] Plug in the power supply, then press the power button. A green light by the button means it is on. Continue with [first-boot-and-wifi.md](first-boot-and-wifi.md).

## Final check before closing the last shell

Ask the user to confirm each:

1. Every motor number matches its slot number, and the Tricap and bottom head numbers match too.
2. All six rod screws enter from the ball side.
3. No cable is wrapped around a link rod or pinched in a shell seam.
4. The base turns freely end to end by hand (power off).
5. With the head lifted to its highest position by hand, the USB cable is not pulled tight.
6. SW1 is on DEBUG.
7. Both ribbons are latched in the right orientation.
8. Every plug on the head PCB (E, F, G, H, SPK, FAN) is fully home.

## Fragile parts

- Ribbon cable latches (ports J and K, and on the camera) are tiny. Lift them with a fingernail; never pull the ribbon with the latch closed.
- The ribbons themselves crease and tear easily. Keep them flat and insert them straight.
- Small screws go into plastic. Stop turning when they are snug.

## If something seems wrong

- Missing part: look inside other parts first. If truly missing, email sales@pollen-robotics.com with a photo and the order number.
- Problems at first power-on (red blinking motors, nothing moves, no hotspot): go to [troubleshooting.md](troubleshooting.md).
