# Hands-on help: when the agent can run commands or control the screen

Use this when you have a shell (Claude Code, Codex, Gemini CLI, Cursor and similar) or computer-use / browser control on the user's computer. In a chat-only app, skip this file and guide the user in words.

## Ground rules

- **Look, then act.** Start with read-only checks. Tell the user what you found before changing anything.
- **Ask before anything that changes the robot or the computer**: joining or leaving a Wi-Fi network, sending Wi-Fi details to the robot, starting an update, installing software, restarting services, anything with `sudo`. Say what it does and wait for a yes.
- **Ask before anything that makes the robot move**, and tell the user to keep hands and objects clear of the head.
- **Never type passwords for the user.** If a Wi-Fi password, SSH password or Hugging Face sign-in is needed, have the user type it themselves. Do not ask them to paste secrets into the chat.
- Do not run resets, reflashing, or file deletion on the robot on your own initiative. Those follow [recovery.md](recovery.md) with the user's explicit agreement.
- The physical robot is out of your reach. Cables, switches and screws are the user's hands; give one instruction at a time.

## Step 1: find the robot (read-only)

Run the bundled check from the skill folder:

```bash
python3 scripts/reachy_doctor.py            # tries reachy-mini.local and the hotspot address
python3 scripts/reachy_doctor.py --scan     # also probes every address on the local network; ask first, home networks only
python3 scripts/reachy_doctor.py 192.168.1.42
python3 scripts/reachy_doctor.py --lite     # Lite or simulator on this computer
```

It prints the robot's status, motor mode, Wi-Fi state and whether an update is available, and changes nothing. On Windows use `python` in place of `python3`.

Without Python, the same checks by hand:

```bash
ping -c 3 reachy-mini.local
curl -s http://reachy-mini.local:8000/api/daemon/status
```

See which Wi-Fi networks the computer can see, to tell whether the robot is broadcasting its hotspot:

- macOS: `system_profiler SPAirPortDataType | grep -i -B2 -A6 reachy` (or have the user open the Wi-Fi menu)
- Windows: `netsh wlan show networks | findstr /i reachy`
- Linux: `nmcli -f SSID,SIGNAL dev wifi list | grep -i reachy`

Interpreting the result:

| Finding | Meaning | Next |
|---|---|---|
| Robot answers on the home network | It is set up and reachable | Step 3 |
| `reachy-mini-ap` is visible | Robot is on, not yet on Wi-Fi | Step 2, or the phone app |
| Neither | Robot is off, still starting, on another network, or not booting | "No hotspot" in [troubleshooting.md](troubleshooting.md) |

## Step 2: Wi-Fi setup through the hotspot (changes things; get a yes first)

The normal route is the Reachy Mini Control app or the phone app ([first-boot-and-wifi.md](first-boot-and-wifi.md)). If you control the screen, drive Reachy Mini Control: open it, click the first-time Wi-Fi link at the bottom, and follow its prompts, pausing for the user to type their Wi-Fi password.

Direct route when the app is not an option:

1. Have the user join the computer to `reachy-mini-ap` (password `reachy-mini`). The computer loses internet while on it; if you are a cloud-connected agent you may lose contact, so give the user all remaining steps first.
2. Confirm the robot answers: `curl -s http://10.42.0.1:8000/wifi/status`
3. List networks the robot can see: `curl -s -X POST http://10.42.0.1:8000/wifi/scan_and_list`
4. Have the **user** run the join command themselves in their own terminal, filling in their details, so the password never passes through you:

   ```bash
   curl -X POST -G http://10.42.0.1:8000/wifi/connect \
     --data-urlencode "ssid=THEIR_NETWORK_NAME" \
     --data-urlencode "password=THEIR_WIFI_PASSWORD"
   ```

   Tell the user beforehand: this writes the Wi-Fi password into their terminal history and into the robot's log. If they later share the robot's log with support, they should remove the `/wifi/connect` line first. The app and phone routes avoid this, so prefer them.

5. The hotspot disappears if the robot joins. Have the user put the computer back on the home Wi-Fi, wait a minute, then repeat Step 1.
6. If the hotspot comes back, the join failed. `curl -s http://10.42.0.1:8000/wifi/error` shows why. Usual causes: wrong password, or a network type the robot cannot join.

These `/wifi/...` routes exist only on the Wireless and are read from the robot software's source; if one returns 404 the software version differs, so fall back to the app.

## Step 3: health check on a reachable robot

Replace `ROBOT` with the address found in Step 1.

Read-only:

```bash
curl -s http://ROBOT:8000/api/daemon/status      # version, state, network address
curl -s http://ROBOT:8000/api/motors/status      # enabled or disabled
curl -s http://ROBOT:8000/update/available       # is an update waiting (Wireless)
curl -s http://ROBOT:8000/api/volume/current
```

The full list of routes for the installed version is at `http://ROBOT:8000/docs` (machine-readable at `/openapi.json`). Check there before using any route not shown here; routes change between versions.

Changes state (ask first):

```bash
curl -s -X POST http://ROBOT:8000/update/start                 # start a software update
curl -s -X POST http://ROBOT:8000/api/motors/set_mode/enabled  # switch motors on; the head stiffens
curl -s -X POST http://ROBOT:8000/api/move/play/wake_up        # robot lifts its head
curl -s -X POST http://ROBOT:8000/api/apps/stop-current-app    # stop the running app
curl -s -X POST http://ROBOT:8000/api/volume/test-sound        # plays a sound
```

During an update keep the robot powered and do not restart it. Poll `/api/daemon/status` until it answers again.

## Step 4: SSH diagnostics (Wireless)

Only when the user is comfortable with it. Have the user open the session themselves (`ssh pollen@ROBOT`) and type the password; then suggest commands for them to run, or run them if they have set up key-based access for you.

Read-only:

```bash
systemctl status reachy-mini-daemon --no-pager
journalctl -u reachy-mini-daemon --no-pager | tail -100
nmcli -f NAME,TYPE,AUTOCONNECT,DEVICE connection show
rpicam-hello --list-cameras          # expect imx708_wide
aplay -l; arecord -l                 # expect "Reachy Mini Audio"
lsusb                                # expect ID 38fb:1001 (Reachy Mini Audio)
```

Changes state (ask first):

```bash
sudo systemctl restart reachy-mini-daemon   # stops any running app
reachyminios_check                          # motors go limp briefly, plays a test sound; put the robot to sleep first
```

See [connecting.md](connecting.md) for the health check and [motors.md](motors.md) for the motor scan.

## Computer use and browser control

- Prefer the robot's HTTP API and the commands above over clicking; they are faster and less error-prone.
- Good uses of screen control: installing and driving Reachy Mini Control, walking through its first-time Wi-Fi flow, using its update and app store screens, opening the Web Bluetooth console page.
- Downloads: get Reachy Mini Control only from https://pollen-robotics.com/reachy-mini/download/ or the `pollen-robotics` GitHub releases, and ask before downloading or installing.
- You cannot operate the phone app. Read the user the steps instead.
- Hugging Face sign-in and any password field: hand control to the user.

## Reporting back

Finish with a short plain summary: what was checked, what was found, what was changed (if anything), and the single next step for the user.
