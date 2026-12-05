# Motor problems

Official diagnosis page: https://huggingface.co/docs/reachy_mini/troubleshooting/motors_diagnosis

Almost every motor problem on a newly built robot is an assembly problem: a motor in the wrong slot, a cable not pushed fully home, or a cable pulled tight. Check those before suspecting a faulty part.

## The nine motors

| Software ID | Software name | Label on the part | Where |
|---|---|---|---|
| 10 | `body_rotation` | F | Base, turns the body |
| 11 to 16 | `stewart_1` to `stewart_6` | 1 to 6 | Lower body, move the head |
| 17 | `right_antenna` | R | Back of the head |
| 18 | `left_antenna` | L | Back of the head |

All sit on one chain of cables, so a single loose plug can hide several motors behind it:

- Power board **D** → 100 mm → base motor (10) → 300 mm → head board **F**
- Head board **E** → 40 mm → right antenna → 100 mm → left antenna
- Power board **B** and **C** → 200 mm each → motors 3 and 4
- Motor 3 → 200 mm → motor 2 → 40 mm → motor 1
- Motor 4 → 200 mm → motor 5 → 40 mm → motor 6

## Read the symptom

Always power off (button off, green light out) before touching cables.

| Symptom | Most likely cause | What to do |
|---|---|---|
| Red blinking and "Overload Error" a few seconds after the very first start, often with two motor arms pointing up | Two head motors are in each other's slots | Open up and compare the number on each motor with the number on its slot. Swap the wrong ones. |
| **All** motors missing, "No motor found" | Power, or the base motor's cables (first in the chain) | Is the power adapter in and the robot on? Then check the 100 mm cable from the power board to the base motor, and the 300 mm cable from the base motor up to the head board port F. The 300 mm plug at the body end sits behind a plastic part and is easy to leave half-seated. |
| Motors 1, 2, 3 missing together, or 4, 5, 6 together | The 200 mm cable from the power board (port B or C) to motor 3 or 4 | Reseat that cable at both ends. |
| Both antennas (17, 18) missing | The 40 mm cable between the right antenna motor and head board port E | Reseat it. |
| One antenna missing | The 100 mm cable between the two antenna motors | Reseat it. |
| One motor missing, neighbours fine | That motor's plug, or the motor was never configured | Reseat. Then update and restart the robot, which reconfigures motors. Still missing: support case. |
| Two motors missing although wiring looks right | Two motors share the same ID | Use the Testbench app (below): "Scan all baudrates", then reflash one at a time with the other affected motor unplugged. |
| One motor blinks red, is in the right slot, and is stiff to turn by hand with power off | Probably a faulty motor | Update and restart once. If it persists, contact support. |
| "Overload Error" repeating on one motor about once a second, in every mode, or wandering from motor to motor | Wiring | Reseat the cables to that motor and the head. If the cable is definitely good, the motor is suspect. |
| One head motor rotates the wrong way or reads a wild angle (for example about -215°) at first start; visible rubbing on the head linkage | Motor arm (horn) fitted at the wrong angle, sometimes from the factory | Stop moving the robot. With that arm pointing straight up, the two line marks on the horn should line up. If not, it needs refitting: contact support with photos. |
| Motors strain, get hot, or the head cannot reach its top position | USB cable inside the head left too tight (assembly step 42), or a cable wrapped around a rod | Power off, lift the head by hand to its highest point and look for a cable going taut. Re-do the cable holder step with the head raised. |
| Motors work, then stop after a while | Thermal protection, or power | Power-cycle. Check the adapter is plugged in. Look for the strain causes in the row above. |
| "Input Voltage Error" | The robot deliberately runs the motors slightly above their nominal voltage | Expected, not a fault by itself. If motors actually stop following commands while it shows, power-cycle, update, and report it to Pollen (a known open issue on battery power). |
| "Electrical Shock Error" | Power problem or a short | Power off. Inspect the red/black power cable and all motor cables for pinching or damage. |
| Commands succeed but nothing moves, no errors | Motors are switched off (robot asleep) | Wake it in the app, or in Python call `enable_motors()` then `wake_up()`. |
| Worked, then stops responding after sleep and wake while the software says all is well | Known software bug | Restart the robot software (Bluetooth tools "Restart the robot software", or a power-cycle). Update to the latest version. |
| Antennas tremble when pointing straight up | Gear play in the small motors | Normal. Current software rests them at a slight angle to avoid it. Update. |
| Antenna sits 90° or 180° off | Known manufacturing variation | Follow the antenna repositioning guide linked from the official troubleshooting page. |
| Head squeaks; dark dust on the rods | Ball joints need cleaning and grease | Official maintenance guide: clean and re-grease one rod at a time. |
| Jerky movement | Robot's computer is overloaded, or (Lite) a poor USB connection | Close heavy apps; try another USB port or cable on a Lite. |
| Head touches the body in some official dances | Expected | Not a fault. |

## Testbench: the official motor diagnosis app

It scans the motor chain and tells you which IDs answer.

1. In Reachy Mini Control, install **Reachy Mini Testbench** from the app store (https://huggingface.co/spaces/pollen-robotics/reachy_mini_testbench).
2. In the desktop app's settings, turn off the motor backend as the official diagnosis page describes, so Testbench can talk to the motors directly.
3. Start Testbench, run **Scan Motors**, then **Check all motors**.
4. A healthy robot shows IDs 10 through 18 at baud rate 1000000. Match any missing IDs against the chain above to find the plug to check.
5. Testbench can also reflash a single motor's configuration.

Command-line equivalent on a Wireless over SSH:

```bash
source /venvs/mini_daemon/bin/activate
python -m reachy_mini.tools.scan_motors --wireless
```

On a Lite, from an SDK install: `python -m reachy_mini.tools.scan_motors`

## When it is a support case

Stop testing and contact support when a motor is stiff or grinding by hand, a part is visibly worn or cracked, or errors persist after slots and cables are verified. Send:

- order number, and where it was bought
- clear photos of the motor numbers in their slots and of the suspect cable ends
- the exact error text
- the robot's log if available (app: Bluetooth tools → Daemon logs; SSH: `journalctl -u reachy-mini-daemon`)

Contacts: sales@pollen-robotics.com (Pollen orders), techsupport@seeed.io (Seeed Studio orders), and the Pollen Robotics Discord linked from the official troubleshooting page, where the engineers answer fastest.
