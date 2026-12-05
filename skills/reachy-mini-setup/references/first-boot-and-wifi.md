# First power-on and Wi-Fi setup (Wireless)

Official page: https://huggingface.co/docs/reachy_mini/platforms/reachy_mini/get_started

The Lite has no Wi-Fi or battery; for a Lite see the "Lite over USB" section of [connecting.md](connecting.md).

## Contents

- Before powering on
- Power button, lights and charging
- Path A: phone app over Bluetooth (recommended)
- Path B: computer and the robot's own hotspot
- Choosing a network that will work
- Straight after setup
- When setup gets stuck

## Before powering on

1. The serial number label under the base: the **last 5 digits are the PIN** the phone app asks for. Have it ready.
2. The user needs a free Hugging Face account (https://huggingface.co/join). The phone flow and the app store both require it.
3. Put the robot in the open with the head free to move. On first wake it lifts its head.

## Power button, lights and charging

The official docs say little here. What is known:

- Plug in the supplied power adapter (7 V, 5 A), then press the push button on the back of the foot. A **green light** by the button means on.
- To restart: press off, wait 5 seconds, press on. For a full power cycle also unplug the adapter for a few seconds.
- The Wireless has a battery (LiFePO4, 2000 mAh). It charges only from the supplied power adapter. **The USB-C port does not charge the robot.**
- There is no battery percentage anywhere. The only indicator is the light changing **green, then orange, then red** as the battery runs down. Runtime is not officially stated; retailer listings say roughly 2 to 4 hours.
- Some owners report the light staying green whenever the adapter is plugged in, which makes on/off hard to read while charging. If unsure whether it is on, unplug the adapter briefly and look again.
- Motor lights blinking red is a motor error, not a battery signal. See [motors.md](motors.md).
- Do the first setup with the adapter plugged in. A power loss during a software update or app install can corrupt the robot's software.

## Path A: phone app over Bluetooth (recommended)

App name: **Reachy Mini** (iOS App Store and Google Play, publisher Pollen Robotics).

1. Power on the robot. Stay within a few metres; this part uses Bluetooth, so the robot does not need Wi-Fi yet.
2. Open the app, accept the terms, choose **Continue with Hugging Face** and sign in.
3. Tap **Set up a new Reachy**.
4. **Find me**: tap the robot in the list. **Unlock Me**: enter the 5-digit PIN and tap **Verify**.
5. **Get Me Online**: pick the home Wi-Fi network, type its password, tap **Connect**.
6. **Bringing it online**: the robot joins Wi-Fi. If its software is old the app updates it first. Robots ship with very old software, so this is normal and can take several minutes. Keep the robot powered and the app open.
7. **Link me to Hugging Face**: with the phone on the same Wi-Fi as the robot, tap **Sign in with Hugging Face**, then **Copy code & open Hugging Face**, and confirm the code in the browser.
8. First wake-up tour (optional): put it to sleep, wake it by scratching the top of its head, check the camera view, set the volume, name it.

Screen names change between app versions. If the user's screen does not match, go by the meaning of the step.

## Path B: computer and the robot's own hotspot

Use this without a phone, or when the phone app cannot find the robot.

1. Install **Reachy Mini Control** on the computer: https://pollen-robotics.com/reachy-mini/download/ (macOS is the best-supported version; Windows and Linux work but are less polished).
2. Power on the robot and wait a minute or two. A robot with no saved Wi-Fi broadcasts its own network:
   - Network name: `reachy-mini-ap`
   - Password: `reachy-mini`
3. In Reachy Mini Control, click the link at the bottom of the start screen. Depending on version it reads **First time WiFi setup** or **First time connecting...**. Follow it: it has the computer join `reachy-mini-ap`, then asks for the home Wi-Fi name and password.
4. Click **Connect**. If it works, `reachy-mini-ap` disappears and the robot joins the home network. If it fails, the hotspot comes back so the user can retry.
5. Reconnect the computer to the home Wi-Fi. The app should now discover the robot.
6. In the app, sign in to Hugging Face when asked, then update: gear tab, **System Updates**, **Check for updates**, **Update now**.

Details the docs leave out:

- While the computer is on `reachy-mini-ap` it has no internet. That is expected.
- While on the hotspot, the robot itself is normally at `10.42.0.1` (so `http://10.42.0.1:8000/docs` should answer). This comes from the robot software's source code; the official docs do not mention it.
- **The old browser dashboard is gone.** Older videos and posts show a web page at `http://reachy-mini.local:8000` or `/settings` for Wi-Fi setup and updates. Current software shows only a notice there pointing to Reachy Mini Control. Use the app.
- An agent with a shell can do the hotspot step directly; see [agent-hands-on.md](agent-hands-on.md).

## Choosing a network that will work

- Use a normal home network where devices can see each other. **Guest networks, hotel, office, school and conference Wi-Fi usually block device-to-device traffic** ("client isolation"); setup then fails at the last step or the robot becomes unreachable.
- Networks that need a web sign-in page or a username plus password (WPA-Enterprise) are not supported by the setup flow.
- Wi-Fi names containing accented or other non-ASCII characters have failed to join for some owners. Rename the network or use a phone hotspot.
- The robot needs working internet DNS. One owner's robot kept waking and going back to sleep because a Pi-hole ad blocker delayed its lookups. If the network uses DNS filtering, allow the robot through.
- The radio is dual band (2.4 and 5 GHz). There are no confirmed band-specific problems.
- No suitable network? A phone hotspot with both the robot and the computer joined to it works.

## Straight after setup

1. **Update the robot** if the app has not already (gear tab, System Updates). Robots ship on software from 2025 and most early bugs are fixed in current releases.
2. **Keep versions in step.** The robot software, the desktop app, and any Python SDK on the computer should all be current. Version mismatches cause "lost connection" and missing-module errors.
3. Try it: in Reachy Mini Control use the Controller tab to move the head, then Applications, Discover Apps, install one, press Start. Only one app runs at a time.
4. Security, worth mentioning once: the robot's control interface has no password, so anyone on the same network can drive it and see its camera. Its SSH login also has a well-known default password. Keep it on a trusted home network, and anyone who uses SSH should change the password with `passwd`. System images before 0.2.4 have a known flaw that lets someone already logged in to the robot gain full control (CVE-2026-53605). Updates from the app do not fix it; the fix is reflashing to image 0.2.4 or later, or the manual workaround in Pollen's advisory on the `reachy-mini-os` GitHub repository. For a robot on a trusted home network this is low risk.

## When setup gets stuck

| What the user sees | What to do |
|---|---|
| Phone app never lists the robot | Allow Bluetooth permission for the app. Stand next to the robot. Power-cycle the robot. Update the phone app. Otherwise use Path B. |
| PIN rejected | Re-read the last 5 digits of the SN under the base. If the audio board was ever replaced, the PIN is different; see [recovery.md](recovery.md). |
| "Forget the old pairing" or Bluetooth keeps dropping | Remove the robot from the phone's Bluetooth settings and start again. |
| Fails at the last step, or the robot joins Wi-Fi and then cannot be found | Almost always a guest or isolated network, or phone and robot on different networks. Use a normal network or a phone hotspot. If the robot is now stuck on the bad network, use **Forget all Wi-Fi networks** in the app's Bluetooth tools ([recovery.md](recovery.md)). |
| Hugging Face sign-in fails on a freshly set-up robot | Fixed in robot software 1.15.1. Update, reboot the robot, sign in again. |
| Android phone on the same Wi-Fi times out | Known on recent Android versions (local network permission). Check the app's permissions, or use the desktop app. |
| "Reflash required" | The software is too old to update itself. See reflashing in [recovery.md](recovery.md). |
| `reachy-mini-ap` never appears | Go to "No hotspot" in [troubleshooting.md](troubleshooting.md). |
| Update sits on "Please wait" for a long time | Do not cut power. See "Update stuck" in [troubleshooting.md](troubleshooting.md). |
