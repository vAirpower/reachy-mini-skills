# Connecting to the robot: Wi-Fi, USB, Ethernet, SSH, Python

## Contents

- Which connection works for which robot
- "Can I set up the Wireless over USB?"
- Finding the robot on the network
- Wired link for the Wireless (USB-C to Ethernet)
- Lite over USB
- Reachy Mini Control (desktop app)
- SSH into a Wireless
- Python SDK on a computer
- Addresses and ports

## Which connection works for which robot

| | Wireless | Lite |
|---|---|---|
| Wi-Fi | Yes, the normal way | No |
| USB-C cable to computer | **No** (see below) | Yes, the only way |
| Ethernet | Yes, with a USB-C-to-Ethernet adapter | No |
| Bluetooth | Setup and recovery only | No |
| Runs on its own | Yes (computer inside, battery) | No, needs a computer and wall power |

## "Can I set up the Wireless over USB?"

No. This is the most common misunderstanding. On the Wireless the outside USB-C port is an accessory port (for things like a USB stick). Plugging it into a computer gives no connection, and it does not charge the robot either. The official docs state this directly.

What to offer instead:

1. Wi-Fi setup by phone or by the robot's hotspot: [first-boot-and-wifi.md](first-boot-and-wifi.md).
2. A wired network link through a USB-C-to-Ethernet adapter (below).
3. The one real USB use on a Wireless is reflashing its system through an internal port, which is a recovery procedure: [recovery.md](recovery.md).

## Finding the robot on the network

The robot announces itself as `reachy-mini.local`. Try in order:

1. Open Reachy Mini Control. It discovers robots automatically and, since v0.9.27, accepts a typed IP address.
2. Open `http://reachy-mini.local:8000/docs` in a browser. A page titled with the API means the robot is reachable.
3. If the name does not resolve:
   - Look up the robot's IP address in the router's list of connected devices and use `http://<that address>:8000/docs`.
   - On a home network, run the bundled check with a network sweep: `python3 scripts/reachy_doctor.py --scan`
   - Some browsers do not resolve `.local` names; try Safari, Edge or Firefox, or use the IP address.
   - On Windows, `.local` lookups can fail or pick IPv6. Using the IP address is the dependable fix; adding a hosts-file entry for `reachy-mini.local` also works.
   - VPN software on the computer often blocks local devices. Disconnect it.
4. If nothing finds it, the robot is probably not on this network. It may still be broadcasting `reachy-mini-ap`, or it joined a different or isolated network. See [troubleshooting.md](troubleshooting.md).

A robot that has been renamed in the app may announce a different name. Use the app's discovery or the IP address.

## Wired link for the Wireless (USB-C to Ethernet)

The docs recommend this but give no steps. What is known:

- Plug a USB-C-to-Ethernet adapter into the robot's USB-C port and run an Ethernet cable to the **router or a switch**. The robot then gets an address from the router like any wired device, and everything works as over Wi-Fi.
- Find it as above (router device list, the app, or `reachy_doctor.py --scan`).
- Owners have used this to rescue robots whose Wi-Fi setup failed.
- Cabling straight from the robot to a computer's Ethernet port is not documented and usually will not work without setting up connection sharing on the computer. Go through the router.

## Lite over USB

1. Plug in the Lite's power supply. USB alone cannot power the motors.
2. Connect the USB-C cable to the computer. Use a data cable; charge-only cables fail silently.
3. Open Reachy Mini Control, which detects the robot, or run `reachy-mini-daemon` from an SDK install.

Platform notes:

- Linux needs udev rules and membership of the `dialout` group. The exact commands are on the official install page under the Linux steps: https://huggingface.co/docs/reachy_mini/SDK/installation. Log out and back in afterwards.
- macOS "Multiple Reachy Mini serial ports found": the same device is listed twice. Start the daemon with the port named explicitly: `reachy-mini-daemon --serialport /dev/cu.wchusbserialXXXX` (use the name from the error).
- Windows "Could not find port: COMx": unplug, replug, restart the app. List ports in PowerShell with `[System.IO.Ports.SerialPort]::GetPortNames()`.

## Reachy Mini Control (desktop app)

Download: https://pollen-robotics.com/reachy-mini/download/

- macOS (Apple silicon and Intel): well supported.
- Windows x64: works; expect rough edges. If updates fail with "os error 32" or a port 8000 conflict, close the app, end leftover `python.exe` processes in Task Manager, reopen.
- Linux x64: least polished. The live camera view may show "stream not available". No ARM Linux build (Jetson, Raspberry Pi, Surface ARM); use the Python SDK there.
- What it does: discover and connect, move the robot (Controller tab), play expressions, install and run apps (Applications), update the robot and change its Wi-Fi (gear tab).
- While an app is running on the robot it owns the robot. Stop it before running Python scripts.
- It replaces the old browser dashboard at port 8000, which now only shows a notice.

## SSH into a Wireless

For people comfortable with a terminal. Not needed for normal use.

```bash
ssh pollen@reachy-mini.local
```

- User `pollen`. The documented default password is `root`. Newer system images may differ; if it is refused, check the official get-started page.
- Change the password after first login with `passwd`.
- Useful once in:
  - `systemctl status reachy-mini-daemon` shows whether the robot software is running.
  - `journalctl -u reachy-mini-daemon -f` shows its live log.
  - `sudo systemctl restart reachy-mini-daemon` restarts it (wait about 30 seconds before using the robot).
  - `reachyminios_check` is the built-in health check. It is not a passive check: it briefly switches the motors off (the head goes limp), plays and records a test sound, and restarts the robot software itself. Put the robot to sleep first. On current system images (0.2.4 and later) run it with the robot software running. Only on older images, which report false camera and audio failures, stop the software first (`sudo systemctl stop reachy-mini-daemon`), run the check, then start it again.
- Software lives in `/venvs/mini_daemon` (robot software) and `/venvs/apps_venv` (apps). Manual edits there are overwritten by updates.

## Python SDK on a computer

Official install guide: https://huggingface.co/docs/reachy_mini/SDK/installation

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv reachy_mini_env --python 3.12
source reachy_mini_env/bin/activate
uv pip install "reachy-mini"
```

Windows: install uv with `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"` and activate with `reachy_mini_env\Scripts\activate`.

- Use Python 3.12. Current releases require 3.11 or newer even though some doc pages still say 3.10.
- Keep uv and pip current (`uv self update`); old versions fail on recent releases.
- Linux also needs `sudo apt-get install libportaudio2`, and receiving the Wireless camera and audio remotely needs a manual GStreamer setup (https://huggingface.co/docs/reachy_mini/SDK/gstreamer-installation). Movement works without it.
- **The SDK version on the computer must match the robot's software version.** Update both: `uv pip install -U reachy-mini` and the robot's System Updates.

First script, with the computer on the same network as the robot:

```python
from reachy_mini import ReachyMini

with ReachyMini() as mini:
    mini.enable_motors()
    mini.wake_up()
    mini.goto_target(antennas=[0.5, -0.5], duration=0.5)
```

- `ReachyMini()` finds a Lite on USB or a Wireless on the network by itself. Force one with `ReachyMini(connection_mode="network")` or `"localhost_only"`.
- If commands run without error but nothing moves, the motors are switched off. `enable_motors()` then `wake_up()` fixes it; `wake_up()` alone does not.
- Errors mentioning Zenoh or port 7447 come from software older than 1.5.0. Update both sides.

For writing robot programs beyond this, the official agent guide is the right source: https://github.com/pollen-robotics/reachy_mini/blob/main/AGENTS.md

## Addresses and ports

| What | Where |
|---|---|
| Robot name on the network | `reachy-mini.local` |
| Robot while on its own hotspot | `10.42.0.1` |
| Hotspot | name `reachy-mini-ap`, password `reachy-mini` |
| Control API | `http://<robot>:8000/api` |
| API explorer | `http://<robot>:8000/docs` |
| Status check | `http://<robot>:8000/api/daemon/status` |
| An app's own web page | usually `http://<robot>:8042` |
| SSH | port 22 |
| Lite or simulator | same paths on `http://localhost:8000` |
