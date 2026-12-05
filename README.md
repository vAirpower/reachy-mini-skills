# Reachy Mini Setup Skill

An add-on for AI assistants (Claude, ChatGPT, Codex, Gemini and others) that turns them into a patient helper for **building, connecting and troubleshooting a [Reachy Mini](https://huggingface.co/docs/reachy_mini/) robot**.

You bought the kit, you're partway through the build or stuck at setup, and you have a question the manual doesn't answer. Install this, then just ask.

> Unofficial community project. Not affiliated with or endorsed by Pollen Robotics or Hugging Face. The [official documentation](https://huggingface.co/docs/reachy_mini/) is excellent and remains the source of truth; this fills the gaps around it.

## What it helps with

- **Assembly coaching.** All 51 steps of the Wireless build, one at a time, with checkpoints at the spots that are painful to undo (motor slots, rod screws, ribbon cables, the SW1 switch).
- **First power-on and Wi-Fi setup.** The phone app route, the hotspot route, which networks won't work, and what the lights mean.
- **Straight answers on USB.** A Wireless can't be set up over a USB-C cable to your computer. The skill explains why and what works instead (Wi-Fi, or an Ethernet adapter).
- **Troubleshooting by symptom.** Red blinking motors, "no hotspot", robot can't be found, stuck updates, silent microphone, missing camera, app crashes.
- **Recovery.** Bluetooth rescue tools, factory software restore, and when reflashing is really needed.
- **Hands-on help.** If your assistant can run commands on your computer (Claude Code, Codex, Gemini CLI, Cursor), it can find the robot on your network and check its health for you, asking before it changes anything.

It covers the **Wireless (Wi-Fi)** model in depth and the **Lite** for connection and troubleshooting.

It does not teach programming the robot. For that, point your assistant at Pollen's official [AGENTS.md](https://github.com/pollen-robotics/reachy_mini/blob/main/AGENTS.md).

## Things you can ask once it's installed

- "I'm building a Reachy Mini Wireless and I'm on step 17. What should I double-check before moving on?"
- "I finished the build. Walk me through turning it on and getting it on Wi-Fi."
- "Two of the motors are blinking red and the head won't lift."
- "I plugged the USB-C cable into my Mac and nothing shows up."
- "The reachy-mini-ap network never appears."
- "Find my Reachy Mini on the network and tell me if it's healthy." (assistants that can run commands)

## Install

Pick your assistant. Each takes a minute or two.

| Assistant | Easiest way |
|---|---|
| [Claude desktop app or claude.ai](#claude-desktop-app-or-claudeai) | Upload a ZIP |
| [Claude Code](#claude-code) | Two commands |
| [ChatGPT](#chatgpt) | Upload a ZIP, or use a Project |
| [OpenAI Codex](#openai-codex) | One command |
| [Gemini CLI](#gemini-cli) | One command |
| [Cursor, GitHub Copilot, and others](#cursor-github-copilot-and-other-coding-assistants) | One command |
| [Anything else](#any-other-ai-chat-app) | Upload one file |

### Claude desktop app or claude.ai

1. Download **`reachy-mini-setup.zip`** from the [latest release](https://github.com/vAirpower/reachy-mini-skills/releases/latest). Don't unzip it. (The green "Code → Download ZIP" button gives a different file that won't work here.)
2. In Claude, open **Settings → Capabilities** and make sure **Code execution and file creation** is switched on.
3. Open **Customize → Skills** (in the desktop app the sidebar entry may be labelled **Plugins**).
4. Click **+**, then **Create skill → Upload a skill**, and choose the ZIP.
5. Make sure the skill's toggle is on.

Start a new chat and ask a Reachy Mini question. Claude loads the skill on its own. Custom skills are available on paid Claude plans; on Team and Enterprise plans an admin may need to enable skills first.

### Claude Code

Inside Claude Code, run:

```
/plugin marketplace add vAirpower/reachy-mini-skills
```

```
/plugin install reachy-mini-setup@reachy-mini-skills
```

Then ask your question, or type `/reachy-mini-setup:reachy-mini-setup` to call it directly.

To update later: `/plugin marketplace update reachy-mini-skills`.

### ChatGPT

**If your ChatGPT has Skills** (currently Business, Enterprise and Edu workspaces): sidebar **Plugins → Plugin Directory → Skills → Add → Upload from your computer**, and choose `reachy-mini-setup.zip` from the [latest release](https://github.com/vAirpower/reachy-mini-skills/releases/latest).

**Everyone else (Free, Plus, Pro):** use a Project.

1. Download [`reachy-mini-setup-all-in-one.md`](dist/reachy-mini-setup-all-in-one.md) (open the link, then click the download icon).
2. In ChatGPT, create a new **Project** called "Reachy Mini".
3. Add the downloaded file to the Project's files.
4. In the Project's instructions, paste: `Use the attached Reachy Mini setup guide to help me build, set up and troubleshoot my Reachy Mini robot. Go one step at a time.`
5. Ask your questions inside that Project.

### OpenAI Codex

In a terminal (needs a current [Node.js](https://nodejs.org), version 22.20 or newer):

```bash
npx skills add vAirpower/reachy-mini-skills -g -a codex
```

Restart Codex. Ask your question, or type `$reachy-mini-setup` to call it directly.

Alternative with no Node.js: copy the `skills/reachy-mini-setup` folder from this repo into `~/.agents/skills/`.

### Gemini CLI

```bash
gemini skills install https://github.com/vAirpower/reachy-mini-skills.git --path skills/reachy-mini-setup
```

### Cursor, GitHub Copilot, and other coding assistants

The [skills installer](https://github.com/vercel-labs/skills) works with most coding assistants. It asks which ones you use:

```bash
npx skills add vAirpower/reachy-mini-skills -g
```

GitHub Copilot users can also run:

```bash
gh skill install vAirpower/reachy-mini-skills reachy-mini-setup --scope user
```

Manual install for any assistant that supports Agent Skills: copy the `skills/reachy-mini-setup` folder into that assistant's skills folder (for example `~/.claude/skills/`, `~/.agents/skills/`, `~/.cursor/skills/`, `~/.copilot/skills/`).

### Any other AI chat app

Download [`reachy-mini-setup-all-in-one.md`](dist/reachy-mini-setup-all-in-one.md), attach it to your chat, and say: "Use this guide to help me with my Reachy Mini."

## What's inside

```
skills/reachy-mini-setup/
├── SKILL.md                      Start here: triage, key facts, how to help
├── references/
│   ├── assembly.md               51-step build with checkpoints
│   ├── first-boot-and-wifi.md    Power, lights, phone setup, hotspot setup
│   ├── connecting.md             Wi-Fi, USB, Ethernet, desktop app, SSH, Python
│   ├── troubleshooting.md        Symptom → cause → fix
│   ├── motors.md                 Motor errors and the cable chain
│   ├── recovery.md               Bluetooth tools, resets, reflashing
│   └── agent-hands-on.md         For assistants that can run commands
└── scripts/
    └── reachy_doctor.py          Read-only "find my robot and check it" script
```

You can also run the check script yourself, with nothing installed but Python:

```bash
python3 skills/reachy-mini-setup/scripts/reachy_doctor.py --scan
```

It looks for the robot on your network and prints its status. It never changes anything on the robot. `--scan` probes every address on your local network, so use it at home, not on an office or school network.

## Where the information comes from

Checked on 4 December 2026 against robot software 1.15.1 and Reachy Mini Control 0.9.39:

- The official [Reachy Mini documentation](https://huggingface.co/docs/reachy_mini/) and [assembly guide](https://huggingface.co/spaces/pollen-robotics/Reachy_Mini_Assembly_Guide)
- The open-source [robot software](https://github.com/pollen-robotics/reachy_mini) and its release notes
- Several hundred public issue reports across Pollen Robotics' GitHub repositories
- Published build logs and reviews from owners

The robot's software changes quickly. If something here doesn't match what you see on screen, trust the screen and the official docs, and please [open an issue](https://github.com/vAirpower/reachy-mini-skills/issues) so it gets fixed.

## Safety notes

- Switch the robot off (no green light) before touching anything inside it. The battery ships charged.
- Use only the supplied power adapter.
- Your assistant should ask before changing anything on your robot or computer. Type passwords yourself; don't paste them into a chat.
- The robot's control interface has no password. Keep it on a home network you trust.

## Contributing

Found a fix that isn't here, or something out of date? Issues and pull requests are welcome. Please include your robot model, software version, and a link to a source where possible.

After editing files under `skills/`, run `./tools/build.sh` to regenerate the downloadable files in `dist/`.

## License

[MIT](LICENSE). Reachy Mini is a product of Pollen Robotics and Hugging Face; names are used here only to describe compatibility.
