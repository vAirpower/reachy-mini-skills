# Recovery: Bluetooth tools, resets and reflashing

Official pages:
- Reset: https://huggingface.co/docs/reachy_mini/platforms/reachy_mini/reset
- Bluetooth tools: https://huggingface.co/docs/reachy_mini/platforms/mobile_app/bluetooth_tools
- Reflash: https://huggingface.co/docs/reachy_mini/platforms/reachy_mini/reflash_the_rpi_ISO

Applies to the Wireless. Work down this ladder and stop at the first rung that fixes the problem. Each rung is more disruptive than the one before.

| Rung | Action | Loses |
|---|---|---|
| 1 | Power-cycle | Nothing |
| 2 | Restart the robot software | Nothing saved; stops any running app |
| 3 | Switch to hotspot mode | Nothing saved; robot leaves Wi-Fi until next boot |
| 4 | Forget all Wi-Fi networks | Saved Wi-Fi |
| 5 | Restore factory software | Installed apps and software changes |
| 6 | Reflash the system | Everything; full factory reset |

Tell the user what each rung does before doing it, and get a clear yes before rungs 4, 5 and 6.

## 1. Power-cycle

Button off, unplug the adapter, wait 5 seconds, plug in, button on. Give it a minute or two. Owners report this alone clears most "app cannot connect" and "stuck after switching apps" problems.

## 2 to 5. Bluetooth tools

These work even when the robot is off Wi-Fi, which is why they are the main rescue route.

Ways in:

- **Phone app:** the wrench icon at the top right of the **Your Reachies** list.
- **Reachy Mini Control:** start screen → **First time WiFi setup** → **Try the Bluetooth Console**.
- **Web page:** https://pollen-robotics.github.io/reachy_mini/ in Chrome, Edge or Opera on a computer with Bluetooth.

All ask for the PIN first: the last 5 digits of the serial number under the base.

| Tool (console command) | What it does |
|---|---|
| Status (`STATUS`) | Reports the robot's state. |
| Daemon logs | Shows the robot's log, useful for support. |
| Restart the robot software (`CMD_RESTART_DAEMON`) | Restarts the control software, not the whole robot. |
| Switch to hotspot mode (`CMD_HOTSPOT`) | Leaves Wi-Fi and broadcasts `reachy-mini-ap`. Saved networks are kept; it rejoins them at next boot. |
| Change Wi-Fi network | Enter new Wi-Fi details. |
| Forget all Wi-Fi networks (`CMD_WIFI_RESET`) | Deletes every saved network. The robot then stays on its hotspot until set up again. Use when it keeps joining a network where it cannot be reached. |
| Update software | Runs the update. |
| Restore factory software (`CMD_SOFTWARE_RESET`) | Reinstalls the robot's software from its built-in recovery copy and reboots. About 5 minutes. Fixes corrupted software after a failed update or interrupted install. |

In the raw console, send `PIN_12345` (with the real digits) before any command.

The recovery commands (restart, hotspot, forget Wi-Fi, restore) each restart the robot software, which stops any running app and drops the Bluetooth connection. That is expected; reconnect after a minute.

**PIN does not work:** if the audio board was ever replaced, the label no longer matches. Over SSH run `dfu-util -l` and use the last 5 digits of the `serial` value on the "Reachy Mini Audio DFU" lines.

**Every Bluetooth command returns an error** (owners have seen "GATT Error Unknown"): the system itself is damaged. Go to rung 6.

**Same reset over SSH**, if the robot is reachable but its software is broken: `sudo /bluetooth/commands/SOFTWARE_RESET.sh`. Like the Bluetooth version, it deletes all installed apps.

**Without Bluetooth:** owners report that powering the robot on out of range of its saved Wi-Fi makes it fall back to the hotspot.

## 6. Reflash the system (last resort)

Pollen labels this an expert procedure. It erases the robot's internal storage and requires opening the head. Recommend it only when:

- the app says "Reflash required", or
- the hotspot never appears, SW1 is confirmed on DEBUG, and Bluetooth tools fail, or
- support tells the user to.

Do not walk through it from memory. Have the user open the official reflash page and follow its order exactly; the order of steps matters. Outline, so the user knows what they are in for:

1. Install **Reachy Mini Flasher** on a computer: https://github.com/pollen-robotics/reachy_mini_flasher/releases/latest
   - Builds exist for Apple-silicon Macs and Windows only. No Intel Mac or Linux build; those need the manual method on the official page.
   - The app is unsigned. macOS: allow it with "Open Anyway" in Privacy & Security. Windows: "More info" → "Run anyway".
2. Power off. Open the head to reach the head board.
3. Move switch **SW1** to **DOWNLOAD**.
4. Connect a USB cable from the computer to the internal port marked **USB2** on the head board (not the outside USB-C port).
5. Power on and let the Flasher write the system.
6. Power off, move **SW1 back to DEBUG**, unplug USB, close the head.
7. Power on and do first-time setup again: [first-boot-and-wifi.md](first-boot-and-wifi.md).

The step people forget is returning SW1 to DEBUG. Left on DOWNLOAD, the robot powers its light and fan but never boots.

After reflashing, verify over the hotspot or Wi-Fi: `ssh pollen@reachy-mini.local`, then `reachyminios_check` should print `Image validation PASSED`.
