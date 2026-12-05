# Troubleshooting by symptom

Official page: https://huggingface.co/docs/reachy_mini/troubleshooting

## Contents

- Always first
- Power and startup
- Wi-Fi and finding the robot
- Updates and broken software
- Motors and movement
- Microphone and speaker
- Camera
- Apps and the conversation app
- Desktop app
- Getting help from Pollen

## Always first

These three clear a large share of reports. Do them before deeper diagnosis.

1. **Power-cycle the robot**: button off, unplug the adapter, wait 5 seconds, plug in, button on, wait a minute or two.
2. **Update everything**: robot software (app → gear tab → System Updates), the desktop or phone app itself, and the Python SDK if used. Robots ship on software from 2025, and version mismatches between robot, app and SDK cause many errors.
3. **Restart the computer or phone app** being used to connect.

## Power and startup

| Symptom | Cause | Fix |
|---|---|---|
| Nothing at all when the button is pressed | Battery flat or adapter not connected | Plug in the supplied adapter (not USB-C, which cannot charge it) and try again after a few minutes. |
| Green light and fan run, but no hotspot, nothing on the network, no Bluetooth | Switch **SW1** on the head board is on DOWNLOAD (knocked during assembly, or left there after a reflash) | Power off, open the head, set SW1 to **DEBUG**, power on. If it was already on DEBUG, see "No hotspot" below. |
| Robot lifts its head, then drops back to sleep, repeatedly | Slow or blocked internet name lookups (one owner traced it to a Pi-hole ad blocker) | Let the robot through the DNS filter, or test on a phone hotspot. |
| Robot restarts by itself every few minutes while moving | Old software misreading the power button line | Update. |
| Light stays green whenever the adapter is in, so on/off is unclear | Reported behaviour of the light | Unplug the adapter for a moment to read the true state. |
| Battery level unknown | There is no percentage readout | The button light goes green → orange → red as it runs down. Plug in at orange. |
| Rubber cap on the power button comes off | Reported by owners | Press it back on; contact support if it will not stay. |

## Wi-Fi and finding the robot

| Symptom | Cause | Fix |
|---|---|---|
| **No hotspot**: `reachy-mini-ap` never appears | Several | In order: (1) full power-cycle and wait two minutes; (2) the robot may already be on a saved Wi-Fi network, so look for it there; (3) Bluetooth tools → **Switch to hotspot mode** ([recovery.md](recovery.md)); (4) check SW1 is on DEBUG; (5) connect by USB-C-to-Ethernet adapter to the router and look for it on the network; (6) reflash. |
| Setup finishes entering Wi-Fi details, then the robot cannot be found | Guest or isolated network; phone or computer on a different network; `.local` name not resolving | Confirm both devices are on the same ordinary network. Find the robot's IP in the router's device list and use that. See "Finding the robot" in [connecting.md](connecting.md). |
| Robot joined a network where it is unreachable and the hotspot will not come back | It rejoins its saved network on every boot | Bluetooth tools → **Forget all Wi-Fi networks**, then set up again on a suitable network. Or power it on out of range of that network. |
| `reachy-mini.local` does not open | Name lookup blocked (Windows, some browsers, VPNs, some routers) | Use the IP address. Try another browser. Turn off VPN. Reachy Mini Control accepts a typed IP. |
| Plugged USB-C into the computer and nothing happens (Wireless) | Not supported | See "Can I set up the Wireless over USB?" in [connecting.md](connecting.md). |
| Wi-Fi name shows with `?` characters or "wifi not found" | Non-ASCII characters in the network name | Rename the network, or use a phone hotspot with a plain name. |
| Phone app shows "No Reachy online" with no setup option | Old app version, or robot not yet set up | Update the phone app. Use **Set up a new Reachy**, or the desktop hotspot route. |
| Works at home, not at a hotel, office or event | Client isolation | Phone hotspot with both devices on it, or Ethernet adapter. |
| Robot shows as signed out of Hugging Face after an update | Software 1.12.0 moved to a new sign-in store | Sign in again once. |
| Robot drops off the network after running for a long time | Memory and reconnect bugs in older software | Update. |
| In mainland China, or behind a proxy | Hugging Face unreachable | Official troubleshooting page covers `HF_ENDPOINT=https://hf-mirror.com/` and proxy variables. The desktop app's store does not honour the mirror yet. |

## Updates and broken software

| Symptom | Cause | Fix |
|---|---|---|
| **Update stuck** on "Please wait" on a new robot | The first update from factory software sometimes fails partway and leaves the robot software unable to start | Keep power connected and give it time; cutting power mid-update can corrupt the software. If nothing changes after a long wait, use Bluetooth tools: check **Status** and **Daemon logs**, then **Restart the robot software** and retry the update. If the robot software no longer starts (app cannot connect, but the robot is on Wi-Fi or Bluetooth), run **Restore factory software** from Bluetooth tools ([recovery.md](recovery.md)), then update again. |
| App says "Reflash required" | Software too old to update itself | Reflash: [recovery.md](recovery.md). |
| "Update available" still shown after updating | Desktop app display bug | Restart the app; check the version shown in settings. |
| Robot software will not start after experimenting (missing module errors, installed from a branch) | Broken install | Restore factory software ([recovery.md](recovery.md)). This deletes all installed apps; explain that and get a yes first. |
| Power was lost during an app install and now only SSH works | Corrupted app environment | Restore factory software. |
| Python on the computer: "Lost connection with the server", timeouts, or errors about Zenoh or port 7447 | SDK and robot on different versions | Update both. |
| Python: certificate or SSL errors | Outdated certificate bundle (a 2026 certificate-authority change requires recent `certifi`, `pip`, `uv`) | `uv self update`, `uv pip install -U certifi pip reachy-mini`. On macOS with python.org Python, run "Install Certificates.command". |

## Motors and movement

Red blinking motors, "Overload Error", "No motor found", missing motors, stiff or hot motors, shaking antennas: see [motors.md](motors.md).

Quick ones:

| Symptom | Fix |
|---|---|
| Nothing moves but no error | The robot is asleep with motors off. Wake it in the app; in Python `enable_motors()` then `wake_up()`. |
| Controls in the app do nothing while an app is running | The running app owns the robot. Stop it first. |
| `MoveBusyError` in Python | Another move is still running (behaviour since 1.14.0). Wait for it or stop it. |
| Robot tips when several dances are queued quickly | Fixed in 1.14.0. Update, and do not stack moves. |

## Microphone and speaker

| Symptom | Cause | Fix |
|---|---|---|
| Robot never hears anything; speaker works | **Microphone ribbon cable upside down or not fully seated** (assembly step 47). The most common assembly fault found after the build. | Power off, open the head top, reseat at port K: blue side up, or on an all-black ribbon the "Main Board" text up, latch closed. |
| Still silent after reseating | Old audio firmware (needs 2.1.3 or newer), or a damaged ribbon | Update the robot. A creased or torn ribbon needs replacing; the official troubleshooting page lists the part. Otherwise contact support. |
| Low volume | Old software | Update (robot software 1.2.3 or newer, audio firmware 2.1.4 or newer). Raise volume in the app. |
| "Boxy" sound | Head shell acoustics | Adjustable equaliser setting (`speaker_eq_gains`), described on the official page. |
| Sound test fails and no audio device is found (Wireless), sometimes after days of working | Internal USB audio board dropped off | Power-cycle. If it recurs, report it to Pollen with logs; it is an open issue. |
| `play_sound()` in a script plays nothing | The script exits before the sound plays | Add a short wait before the script ends. |

## Camera

| Symptom | Cause | Fix |
|---|---|---|
| "Camera not found", and **every app fails to start** | Camera ribbon not seated or reversed (assembly steps 28 and 48) | Power off and reseat both ends, matching the official pictures for assembly steps 28 and 48 (the guide shows contacts **down** at the camera end and **up** at head board port J), both latches closed. |
| Image is dark and uniform | Robot is asleep; with the head down the camera looks at the inside of the shell | Wake the robot first. |
| Blurry, cannot focus | Lens ring held by over-tight screws | Loosen the four camera screws about an eighth of a turn. |
| `reachyminios_check` reports camera or audio failures although both work | Old system image (before 0.2.4) where the check collides with the running robot software | See the `reachyminios_check` note in [connecting.md](connecting.md). |
| No live video in the desktop app on Linux | Known limitation | Use macOS or Windows for the live view, or the phone app. |
| Laggy image processing on the robot itself | The onboard Raspberry Pi CM4 is modest | Run heavy vision on a computer instead. |

## Apps and the conversation app

| Symptom | Cause | Fix |
|---|---|---|
| App install fails | Old robot software, or transient | Reboot the robot, update, try again. |
| "An app is already running" | One app at a time | Stop the current app. |
| Conversation app crashes at start with `No module named 'reachy_mini.io.jsonrpc'` | Robot software older than the app needs | Update the robot software. Updating the robot does not update installed apps; reinstall the app too. |
| Conversation app exits right after an update | A saved custom profile no longer matches | Desktop app: "Reset apps environment". On a Wireless, remove and reinstall the app; if that is not enough, see the official troubleshooting page. |
| Conversation app runs but never responds to speech | Microphone path | See the microphone table. |
| An app stops exactly 60 seconds after starting | The desktop app could not reach that app's web page | Known open issue; try starting the app from the phone app. |
| Worry about cost or privacy with the conversation app | Current versions use a Hugging Face-hosted voice backend that needs no API key. Older versions used OpenAI with a key | Audio is sent to a cloud service while the app runs. Stop the app when not in use. Local-model variants exist in the community for people who want audio kept at home. |
| Want an app to start by itself when the robot wakes | Supported in current software | See "startup app" on the official apps page: https://huggingface.co/docs/reachy_mini/SDK/apps |

## Desktop app

| Symptom | Fix |
|---|---|
| macOS: every app crashes on launch, errors about Python or `libgstpython` | Update Reachy Mini Control to the latest version. |
| Windows: updates fail ("os error 32") or port 8000 is in use | Close the app, end leftover `python.exe` processes, reopen. |
| Windows: app installs fail with permission or symlink errors | Official fix: set the environment variable `HF_HUB_DISABLE_SYMLINKS_WARNING=1`. Some owners instead ran Reachy Mini Control as administrator once. |
| "No Internet Connection" in Discover Apps although online | Update the app. |
| Linux AppImage will not start on Wayland | Known open issue; try the `.deb`, or the phone app. |
| Lite or simulator: setup or update of the local environment fails | Settings → "Reset apps environment", then "Full Environment Reset". |

## Getting help from Pollen

When the fault is not solved here, help the user write a good report:

- robot model (Wireless or Lite), where and when bought, order number
- software versions: robot, desktop or phone app, SDK
- what they did, what happened, exact error text, photos or a short video
- logs: phone app → Bluetooth tools → Daemon logs; or over SSH `journalctl -u reachy-mini-daemon --no-pager | tail -200`

Where to send it:

- Discord (fastest; linked from the official troubleshooting page)
- GitHub issues for software bugs: https://github.com/pollen-robotics/reachy_mini/issues
- Hardware, missing parts, warranty: sales@pollen-robotics.com, or techsupport@seeed.io for units bought through Seeed Studio
