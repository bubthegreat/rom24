# Pyrom Deployment Setup

This document describes the complete deployment setup for Pyrom (ROM24 Python MUD) with dev/staging/prod environments, similar to the KBK deployment.

## Overview

Pyrom now has a complete Kubernetes deployment setup with:
- **Docker containerization** using Python 3.12 and UV package manager
- **Four environments**: local (Tilt), dev, staging, and prod
- **Persistent storage** for player data, world data, and system files
- **ArgoCD GitOps** integration for automated deployments
- **TCP ingress** routing for telnet access
- **Tilt** for local development with live reload

## File Structure

```
rom24/
├── Dockerfile                          # Docker image definition
├── .dockerignore                       # Docker build exclusions
├── Tiltfile                            # Tilt configuration for local dev
├── Makefile                            # Build and deployment commands
├── k8s/
│   ├── README.md                       # Kubernetes deployment documentation
│   ├── base/                           # Base Kubernetes manifests
│   │   ├── kustomization.yaml
│   │   ├── pyrom-deployment.yaml      # Main deployment
│   │   ├── pyrom-service.yaml         # ClusterIP service
│   │   ├── pyrom-ingress.yaml         # HTTP ingress
│   │   ├── pyrom-pvc.yaml             # Persistent volume claims
│   │   └── pyrom-configmap.yaml       # Configuration
│   ├── overlays/
│   │   ├── local/                      # Local development (Tilt)
│   │   │   ├── namespace.yaml
│   │   │   ├── kustomization.yaml
│   │   │   ├── pyrom-pvc-patch.yaml
│   │   │   └── pyrom-configmap.yaml
│   │   ├── dev/                        # Development environment
│   │   │   ├── namespace.yaml
│   │   │   ├── kustomization.yaml
│   │   │   ├── ingress-patch.yaml
│   │   │   └── pyrom-configmap.yaml
│   │   ├── staging/                    # Staging environment
│   │   │   ├── namespace.yaml
│   │   │   ├── kustomization.yaml
│   │   │   ├── ingress-patch.yaml
│   │   │   └── pyrom-configmap.yaml
│   │   └── prod/                       # Production environment
│   │       ├── namespace.yaml
│   │       ├── kustomization.yaml
│   │       └── pyrom-configmap.yaml
│   └── ingress-nginx/
│       └── tcp-services-configmap.yaml # TCP port routing
└── argocd/
    ├── pyrom-applicationset.yaml       # ArgoCD ApplicationSet
    └── ingress-nginx-tcp-config.yaml   # ArgoCD TCP config app
```

## Environments

| Environment | Namespace      | Telnet Port | Hostname                      | Log Level | Storage Class |
|-------------|----------------|-------------|-------------------------------|-----------|---------------|
| **Local**   | pyrom-local    | 1337        | localhost                     | DEBUG     | hostpath      |
| Production  | pyrom-prod     | 1337        | pyrom.bubtaylor.com           | WARNING*  | longhorn      |
| Staging     | pyrom-staging  | 1338        | pyrom-staging.bubtaylor.com   | INFO      | longhorn      |
| Development | pyrom-dev      | 1339        | pyrom-dev.bubtaylor.com       | DEBUG     | longhorn      |

\* The Log Level column is what each ConfigMap sets in `PYROM_LOG_LEVEL`. No code reads that variable, so every environment really logs at DEBUG. The code reads `ROM24_LOGGING_LEVEL` (see "Wave 4 upgrade", part 3).

## Quick Start

### Local Development with Tilt (Recommended for Development)

[Tilt](https://tilt.dev/) provides live reload and automatic rebuilds for local development.

**Prerequisites:**
- Docker Desktop with Kubernetes enabled
- [Tilt installed](https://docs.tilt.dev/install.html)

**Start local development:**

```bash
cd rom24
tilt up
```

This will:
- Build the Docker image
- Deploy to `pyrom-local` namespace
- Set up port forwarding to `localhost:1337`
- Watch for file changes and automatically rebuild/restart
- Provide a web UI at http://localhost:10350

**Connect to your local MUD:**

```bash
telnet localhost 1337
```

**Stop Tilt:**

```bash
tilt down
```

### Remote Deployments

### 1. Build and Push Docker Image

```bash
cd rom24
make build
make push
```

### 2. Deploy with ArgoCD (Recommended)

```bash
# Deploy all environments
kubectl apply -f argocd/pyrom-applicationset.yaml

# Deploy TCP routing config
kubectl apply -f argocd/ingress-nginx-tcp-config.yaml
```

### 3. Deploy Manually (Alternative)

```bash
# Deploy production
make deploy

# Deploy staging
make deploy-staging

# Deploy development
make deploy-dev
```

## Persistent Storage

Each environment has three persistent volumes:

1. **pyrom-player-pvc** (1Gi): Player character data
2. **pyrom-world-pvc** (1Gi): World instances and area data
3. **pyrom-system-pvc** (500Mi): System files and logs

Data is automatically initialized from the Docker image on first deployment via init containers.

## Configuration

Environment-specific settings are managed via ConfigMaps:

- **PYROM_PORT**: Server port (default: 1337). It must be a number: an empty value stops the server at start.
- **PYROM_LOG_LEVEL**: Set in each ConfigMap (prod: WARNING, staging: INFO, dev: DEBUG), but no code reads it today. The level the code reads is **ROM24_LOGGING_LEVEL** (a level name such as `INFO` or `WARNING`). When it is unset, the server logs at DEBUG. So every environment logs at DEBUG now.
  <!-- Source: src/rom24/__init__.py, LOGGING_LEVEL = os.environ.get("ROM24_LOGGING_LEVEL", logging.DEBUG); nothing under src/ reads PYROM_LOG_LEVEL. -->
- **Port extras, off by default** (wave 4). Each one is read the same way as `PYROM_PROXY_PROTOCOL`: `1`, `true` or `yes` turns it on, and anything else, or unset, leaves it off. Off gives stock ROM 2.4b6 text. See "Wave 4 and wave 5 upgrade" below.
  - **PYROM_SHOW_DAMAGE_NUMBERS**: a damage line ends with the damage, for example " (10)".
  - **PYROM_DETAILED_INVALID_COMMANDS**: an unknown command says "Huh? '<word>' is not a valid command." instead of "Huh?".
  - **PYROM_LOOK_CONTAINER_SHOWS_CONTENTS**: a bare `look <container>` lists what is inside, like `look in <container>`.
  - **PYROM_REMOVE_ALL**: `remove all` takes off every worn item at once.
  - **PYROM_COLOR_CODES**: the port's colour codes (such as `[R`) turn into colours.
  <!-- Source: src/rom24/settings.py (_env_on and the five settings); tests/test_settings_toggles.py. -->
- **PYROM_PROXY_PROTOCOL**: Read a PROXY protocol header (v1 or v2) at the start of each new connection, so the game sees each player's real address. Bans, the logs and `sockets` use that address. Default: off. Accepted values: `1`, `true`, `yes`.
  - Never set the variable before the route sends headers. While it is on, the game closes any connection that sends no well-formed header within 5 seconds, so every player would be locked out.
  - Turn it on with PROXY v1 (the text header) at the route. First turn on v1 at the TCP route (the proxy in front of the game). Then set `PYROM_PROXY_PROTOCOL=1` and restart the game. Until the restart, the header reaches the name prompt as a bad name ("Illegal name, try another."), and the player types the name again. Once the setting is on, the route may move to v2.
  - Do not start with v2 at the route while the setting is off. A v2 header begins with an empty line, and an empty first line ends the connection at the name prompt (stock does the same), so every player is locked out. If the route can only send v2, switch the route and the setting together, in one short window.
  - While the setting is on, only the proxy may reach the game port. Any client that connects to the game directly can send its own header and claim any address, so block direct access (for example, with a network policy).
  - To turn it off with v1 at the route: unset the variable and restart, then turn PROXY off at the route. With v2 at the route, first move the route to v1 (the setting accepts v1 too), then follow the v1 steps. That path has no lockout window.
- **PYROM_PACKS**: The content packs that are on, by name, with commas between (default: `core`). The packs that one of them depends on come with it. `core` alone is stock ROM 2.4b6. What a player has from a pack or an area that is not on (objects, skills, groups, spell effects) stays in the player's file and comes back with it; an object comes back carried, not worn. A name that no folder under `src/packs` has stops the server at start. `kbk` is in development (see `src/packs/kbk/README.md`): do not set it on the live game.
- **PYROM_DOC_DIR** and **PYROM_AREA_DIR** (wave 5, optional): the server's docs folder and its legacy area folder. Unset, they stay `src/data/docs` and `src/area`, as before. The server creates each one at start when it is missing. Set them only when the server must not write under `src` (for example, a read-only checkout). Most installs leave them unset.
  <!-- Source: src/rom24/settings.py, DOC_DIR and AREA_DIR (os.environ.get with the old defaults). -->

## Two games, two images

One Dockerfile makes both images. `make build` builds them from the same source; the build argument `PACKS` says which packs are on.

| Game | Image | Manifests | ArgoCD applications | Gateway ports |
|---|---|---|---|---|
| Stock ROM 2.4 | `bubthegreat/pyrom` | `k8s/overlays/{dev,prod}` | `pyrom-dev`, `pyrom-prod` (`argocd/` here) | 1338, 1337 |
| KBK | `bubthegreat/pyrom-kbk` | `k8s/kbk/overlays/{dev,staging,prod}` | `kbk-dev`, `kbk-staging`, `kbk-prod` (`argocd/kbk-applicationset.yaml` in the kbk repo) | 8987, 8988, 8989 |

- The tag of the KBK image is in `k8s/kbk/base/kustomization.yaml`. The image updater does not watch it: change it there to roll KBK out.
- The image updater rolls `pyrom-dev` and `pyrom-prod` together, a few minutes after a higher `0.0.x` tag of `bubthegreat/pyrom` is pushed. When the player files must be converted, do that before the push.
- The C server's volumes (`kbk-player-pvc`, `kbk-sys-pvc`, `kbk-data-pvc`) are still in the `kbk-*` namespaces. Nothing mounts them. This engine does not read the C server's player files. To go back to the C server, put the kbk repo's `repoURL`, `targetRevision` and `path` back in its ApplicationSet.
- A new volume holds a `lost+found` folder, so the players folder is never empty there, and the first character does not become the implementor (section 9 of the upgrade notes below). Put an implementor's files on the volume by hand.

## Player files: convert them before you start this build

Builds from 12 December 2026 on keep player files in a new form (`"format": 2`). They do not read the old form. A boot with old files in the players folder stops at once and changes nothing: `Boot failed: <folder> holds <n> characters in the old form. ...`.

Convert a copy, then swap the folders:

1. Stop the game (scale the deployment to 0), so nothing saves. Players lose what they did since their last save (section 10 below).
2. Take a snapshot of the players volume and the system volume. Keep it: it is the only way back.
3. Copy the players folder to a machine with a checkout of the build you are about to start. Run `uv sync` there once.
4. Convert the copy into a new, empty folder. The converter only reads the old one:

   ```bash
   .venv/bin/python tools/convert_players.py <copy of the players folder> <new folder>
   ```

   - Exit code 0: every character converted. The last line says how many.
   - Exit code 1: the characters named `NOT CONVERTED` were not, each with its reason. The others were. Fix the file in the copy, empty the new folder and run it again. A character that is missing in the new folder does not exist in the game: someone else could create that name.
   - Exit code 2: a wrong folder. Nothing was written.
   - Other lines tell of objects the game would have dropped anyway (no file, or a vnum no area has) and of leftover object files that no list names.
5. Put the new folder's contents in place of the players volume's contents. Then start the new build.

The image no longer holds player files (`.dockerignore`). Older images do, in the old form, and the pod's init step copies an image's player files into a players volume that has no `b` folder. So run the init step with this build's image, not an older one, or the boot stops again. The same is true of a fresh clone: the characters under `src/data/players` in git are in the old form, so convert them, or set `PYROM_PLAYER_DIR` to another folder.

To go back, stop the game, restore the snapshot and start the old image. An older build cannot read the new form, so never roll back the image alone.

A player file is now checked when it is read. A hand edit with an unknown field, a wrong type or an unknown flag name stops that one character's login, and the log names the file and the field.

<!-- Source: src/rom24/player_files.py; src/rom24/db.py, _max_pfile_instance_id; tools/convert_players.py; tests/tools/test_convert_players.py. The Docker image has no tools/ folder, so the converter cannot run in the pod. -->

## Reload in the running game

An implementor can give a pack or an area its new version without a restart:

- `reload <pack>` (for example `reload core`) loads all of the pack's code, and every table, help and social again. With the core pack the game stops for about 0.2 seconds.
- `reload <area>` takes the name of the area's folder (`reload midgaard`; `reload kbk/limbo` when two packs have one of that name). It loads the area's code and its rooms, mobs, objects, shops and resets. Rooms change under the players in them. Mobs and objects that are in the game stay as they are; the next reset makes new ones.
- `reload` alone shows the load report.

Everything is read and checked first. When anything is wrong, nothing changes, and the answer is `Not reloaded; the old version stays.` with the reason. An area is also refused when its new version lacks a room someone is in (or an idle player's, or one with a player's corpse), or a mob or an object that the game still has some of.

A race or a class that someone in the game has cannot go either. Objects on the floor of a room that goes are lost; the answer counts them.

Copy the new files into place before you type the command. A restart is still needed for `src/rom24`, for a flag that gets another bit, for an area with another name, and when other packs are on than at the start (PYROM_PACKS, or a pack's `depends` or `replaces: ["areas"]`). Take care with `do_reload.py` itself: a version that loads but fails when it runs leaves no way to reload but a restart.

`tableload` is another word for `reload core`.

<!-- Source: src/rom24/reload.py; src/packs/core/commands/do_reload.py; tests/test_reload.py; tests/test_reload_area.py. -->

## Wave 4 and wave 5 upgrade

Read this before you roll out the first build with the stock-parity wave 4 (the `parity/wave-4` branch) or wave 5 (the `parity/wave-5` branch).

- Wave 4 changes how pfiles are saved. It changes what players see.
- Wave 5 saves pfiles in the same format as wave 4. It changes more of what players and immortals see (sections 5 and 12).
- The backup and rollback rules in sections 1 and 2 cover both waves. A rollback from wave 5 to wave 4 reads wave-5 pfiles. A rollback past wave 4 must restore the players snapshot (section 2).

### 1. Back up first

- Before the rollout, take a snapshot of all three volumes: `pyrom-player-pvc` (the pfiles), `pyrom-world-pvc` and `pyrom-system-pvc`.
- Keep the snapshots until you are sure you will not roll back.

### 2. Never roll back the image alone

- This build saves carried objects in a shorter form. It leaves out each object field that equals the area file: the name, the short and long descriptions, the item type, the weight, the level and the values. On load, it fills those fields from the area file again.
- An older build does not fill them. It loads such an object blank: name '', item_type 0, value [0, 0, 0, 0, 0]. Its next save then writes the blanks for good.
- A build from the December 2026 cleanup wave on saves each password as a scrypt hash. An old SHA-512 hash is replaced at that player's next good login. An older build cannot read a scrypt hash, so that player gets "Wrong password.".
- So a rollback must restore the players snapshot together with the old image. Never roll back the image alone. Play since the snapshot is lost either way.
- Roll back in this order:
  1. Stop the game (scale the deployment to 0), so nothing saves.
  2. Restore the players volume from the snapshot.
  3. Start the old image.

<!-- Source: src/rom24/handler_item.py, Items.file. The whole-branch review loaded such a pfile with master 6df7696 and got every object blank. -->

### 3. Log lines to look for

- `The pfiles hold instance ids up to N; counting on from there.`: once at boot, when a pfile holds a higher instance id than the id tracker. The id counter then jumps to N.
- `Pc.__init__: <name>'s item <old> is also <holder>'s; loaded as <new>.` (or `Items.load_inventory: <name>'s item <old> in container <id> is also <holder>'s; loaded as <new>.` for an object in a container): two pfiles held one object id, so this character got its own copy with a new id, and its next save drops the old id's file (wave 5; see section 12).
- Both are INFO lines. You see them only when the log level is INFO or DEBUG.
- `Buffer overflow. Closing.` (ERROR, wave 6): a connection's waiting output would have reached 32000 characters, so the server closed it (section 12). A `Closing link to <name>.` INFO line follows for a character.
- `POLLNVAL on descriptor <n> (<address>:<port>): its socket was closed elsewhere. Dropping the client.` (WARNING, wave 6): something in the server process closed a connection's socket number that the server still owned. This only happens on the poll path, which the server uses once any descriptor number is 1024 or more. The client is dropped as a lost link: the character goes link-dead and is saved, as when a player hangs up. The socket gives up the number without closing it, because the number may already belong to another file. Nothing should do this. Report it as a bug. `POLLNVAL on the listener's descriptor <n>: it is not open.` (ERROR, logged once; once each ACCEPT_RETRY before wave 7) is the same fault on the listening socket; then no one can connect, so restart the server. On Kubernetes this needs no one: the tcpSocket probes on port 1337 fail once the listener is dead, and the livenessProbe (6 failures, 20 seconds apart) restarts the pod after about two minutes.
- `buffer overflow past size <n>` (ERROR, wave 6): a list stock builds in a BUFFER would have passed 16384 characters, so it was cut there, as stock cuts it (recycle.c add_buf). <n> is the size the buffer had before the piece that did not fit (1024 to 16384). The player sees the list up to the cut, and the connection stays open (section 12). A tell replay buffer logs it once each time it fills: `replay` empties it (stock clear_buf), so it can fill and log again.
- Two WARNING lines can show once at boot (wave 5). The boot walk that finds the highest id skips an id above 999999999999999999 (10^18 - 1), so the id counter never jumps past it. Only a hand edit or a corrupt disk makes such an id. Look at the named file by hand.
  - `Ignoring item file <path>: its id is above 999999999999999999.`: an object file whose name holds such an id.
  - `Ignoring <path>: its instance id is above 999999999999999999.`: a `login.json` whose `id` is such an id.
- `Loaded:` (INFO, once at the end of the boot): the load report. It has a line for each pack, and for each area with code, with how many things of each kind it added. Then come `Overrides:` (what took the place of what), `Missing:` (a name that something uses and nothing has, such as a mob's special procedure; also an ERROR line when it is found) and `Failed:` (what did not load, and why).
- An area with a wrong file is left out, and the rest of the world loads. The server logs it and posts it to Discord once (subsystem `load_area <area>`). Exits into that area lead nowhere. If the area that is left out has the temple, limbo or the school, no one could enter the game, so the boot stops.
- A pack file that fails to import (wave 6): the server logs it and posts it to Discord once per file. The Discord subsystem is `load_pack_code <pack>/<dir>/<file>`, for example `load_pack_code mypack/commands/do_x.py`. The other files still load, but that file's commands or spells are missing.
- `Boot failed: <error>` (CRITICAL, wave 6, widened in wave 7): a step before the game loop's first pulse raised. Since wave 7, one wrap covers all of that setup: binding the game port, loading the command and spell code (`load_pack_code`), the signal handlers, the harness setup (`harness_init`, `lockstep_open`), `db.boot_db()`, the first instance save and the boot notice. Wave 6 covered only `db.boot_db()`. The server then posts the error to Discord once, with subsystem `boot`, and exits with the traceback. On k8s this is a crash loop, with about one Discord post per restart (the dedup lives inside one process). A port that is already taken logs `Unable to create the server socket: <error>` (CRITICAL) just before it. A second line, `The boot failure report may not have been delivered.` (WARNING), means the post did not flush in time. `Could not report the boot failure.` (WARNING, with a traceback) means the report itself failed; the boot's own error still ends the process. An error while Python first imports the server's code, before any of this setup runs, is not covered: it shows only in the console log.
- The id ceiling (wave 6). Only a hand-edited pfile or instance tracker gets near it.
  - `The instance id counter starts at <n>; the ceiling is 999999999999999999, so <k> ids are left.` (WARNING, once at boot): the id counter starts within 10**12 of the ceiling. The counter is the higher of the instance tracker file and the highest id in the pfiles. `<k>` is 0 when the counter is at or above the ceiling. Wave 6 checked only the pfiles, and its line began `The pfiles hold instance id <n>`; wave 7 checks the counter, so a hand-edited tracker warns too.
  - When the counter reaches the ceiling, every new object fails with `InstanceIdCeilingError: No instance id is left: the next id, <n>, is above the ceiling 999999999999999999 (instance.MAX_PFILE_ID). ...`. Each failure is reported to Discord. If it happens during boot, the server crash loops. Fix the id by hand.
- `Pc.__init__: <name>'s item <id> is still live from an earlier login; keeping it.` (WARNING, wave 6): a character logged in while an object from its earlier login was still in the game. The login keeps that live object. It is rare and harmless alone. Report it if it repeats.
- The setting the code reads is `ROM24_LOGGING_LEVEL`. When it is unset, the level is DEBUG, so these lines show. Do not set it to `WARNING` during the rollout, or the INFO lines are hidden.
- `PYROM_LOG_LEVEL` (WARNING in the prod ConfigMap) does nothing today. No code reads it.
- The log files rotate at 10 MB and keep 5 old files (10 MB each).
- Retention is short. At DEBUG, the server logs every line a player types ("Char <name> ran <line>"). So `info.log` and its 5 old files (6 x 10 MB) may hold only hours of play on a busy server. Grep for the copy lines (`loaded as`) soon after each player's first login with the new build, before rotation drops them.
- The lines go to the container's console (`kubectl logs`) and to `.rom24/info.log` in the home directory of the user that runs the server.

<!-- Source: src/rom24/__init__.py (ROM24_LOGGING_LEVEL, default DEBUG; console and info.log handlers; RotatingFileHandler maxBytes 10 MB, backupCount 5); src/rom24/handler_pc.py, Pc.interpret (logger.debug "Char %s ran %s"), _load_pfile_object; src/rom24/handler_item.py, Items.load_inventory; src/rom24/db.py, MAX_PFILE_ID, _max_pfile_instance_id (the instance id walk at boot) and init_instance (the warning near the ceiling); src/rom24/pyom.py, pyom (the one boot-failure wrap); src/rom24/lifecycle.py, on_boot_failure. -->

### 4. One-time pfile repairs

`tools/convert_players.py` does these four fixes, for a character whose file does not say they were done (`"repairs": ["wave4"]`):

- Trust 1 on a character above level 1 becomes 0.
- Condition `[48, 48, 48, 0]` becomes `[0, 48, 48, 48]` (an old bug swapped two values).
- Played time 0 on a character above level 1 becomes level × 3 × 3600 seconds. So `score` shows a higher age, and xp gains change.
- An old pet gets its stock armor (ten times the old value) and loses a leaked ACT_CLERIC flag.

<!-- Source: tools/convert_players.py, convert_player and convert_pet. -->

### 5. Behaviour that is now off by default

The live server had these on before. Now each one is off by default, which gives stock text. Each one has an environment switch (see "Configuration" above). Set it to `1` to keep the old behaviour.

| Behaviour | Switch |
|---|---|
| Damage numbers at the end of a damage line | `PYROM_SHOW_DAMAGE_NUMBERS` |
| The detailed "Huh? '<word>' is not a valid command." | `PYROM_DETAILED_INVALID_COMMANDS` |
| A bare `look <container>` lists its contents | `PYROM_LOOK_CONTAINER_SHOWS_CONTENTS` |
| `remove all` | `PYROM_REMOVE_ALL` |
| Colour codes | `PYROM_COLOR_CODES` |

- With colour codes off, a colour code prints as typed. This includes codes in live titles, descriptions, prompts and notes, for example `[R`.
- Player-set text now prints exactly as typed (parity wave 5). This covers titles, descriptions, prompts, notes, aliases, `smote`, echoes, names set with `string` and the ban list. The escapes `[[` and `]]` in that text no longer print as `[` and `]`.
- So text saved with the old escapes shows the brackets doubled. A title saved as `[[Hero]]` used to print `[Hero]`. Now it prints `[[Hero]]`.
- `PYROM_COLOR_CODES=1` keeps the old reading. With it on, `[[` prints as `[`, `]]` prints as `]`, and colour codes turn into colours.
- Before the rollout, you can scan a copy of the players volume (read-only) for the old escapes. This lists each pfile that holds `[[` or `]]` (it does not look for colour codes):

  ```bash
  grep -rlF -e '[[' -e ']]' <copy of the players volume>
  ```

  A pfile is pretty-printed JSON, so its own nested lists never put two brackets together. A match is in a text field. Notes are saved on the system volume, under `notes/`. Scan a copy of that folder the same way. Fix such text by hand while the character is offline, or set `PYROM_COLOR_CODES=1`.

<!-- Source: src/rom24/settings.py (the five settings); src/rom24/miniboa/terminal.py, color_convert (codes off: stock_text) and as_typed (codes off: escape, so "[[Hero]]" reaches the reader as "[[Hero]]"; codes on: the text as it is). tests/gameplay/test_wave5_player_text.py pins both readings. -->

### 6. Telnet GA

- The game now sends telnet GA (go ahead) after the prompt only for a character with the COMM_TELNET_GA flag, as stock does. Before, it sent GA after every prompt built from a prompt string (a player's `prompt` setting).
- No player command turns the flag on. A client that finds the prompt by GA will see a change.

<!-- Source: src/rom24/comm.py, process_output (stock comm.c 1277-1278); master's comm.py bust_a_prompt sent IAC GA after each prompt string. -->

### 7. Stock pacing

- Each player runs one line of input per pulse. There are 4 pulses a second. Lines typed ahead wait in order, and none are dropped.
- A wait state (WAIT_STATE, the lag after a command such as `bash` or `save`) holds the player's next line until the lag ends.
- Scripts and triggers that send bursts of commands run slower than before.
- The flood kick: if 1014 bytes of a player's input are still waiting when a pass ends, and more input comes, the server sends `*** PUT A LID ON IT!!! ***` and closes the connection, as stock does. In practice, this hits one line longer than 1014 bytes, or a large paste sent while the player is lagged.

<!-- Source: src/rom24/comm.py, process_input (stock comm.c 750-757) and game_loop; src/rom24/miniboa/telnet.py, INPUT_CAP and socket_recv (stock comm.c 1040-1049). -->

### 8. Environment checks

- `PYROM_PORT` must be a number. An empty value stops the server at start.
- The Docker HEALTHCHECK and the Kubernetes probes check port 1337. Change them too if you change `PYROM_PORT`.
- `PYROM_HARNESS` must stay unset. It is for the differential test harness only. It adds test commands, and with `PYROM_LOCKSTEP_PORT` also set, the server waits for a test controller and never runs the game. With `PYROM_RNG_TRACE` also set (wave 5), it writes every random draw to a file.

<!-- Source: src/rom24/settings.py (PORT = int(...); harness_on); src/rom24/comm.py, harness_init, lockstep_open and lockstep_accept; src/rom24/rng_trace.py (on only when PYROM_HARNESS and PYROM_RNG_TRACE are both set at boot); Dockerfile HEALTHCHECK; k8s/base/pyrom-deployment.yaml probes. -->

### 9. Mount the players volume before the port opens

- If the players directory is empty, the first character created becomes an implementor (level 60). This is a port convenience for a new install. An image no longer brings any character with it, so every new install starts this way: create your own character before others can connect.
- So the players volume must be mounted, and restored if needed, before players can connect. An empty or missing volume hands the first visitor full control.

<!-- Source: src/rom24/nanny.py, the first-player promotion (os.listdir(settings.PLAYER_DIR) is empty). -->

### 10. No save on shutdown

- On SIGTERM (a rollout or a pod restart), the game loop stops. It does not save the players first. A circuit-breaker halt does not save them either.
- Each playing character is saved on `save`, on `quit`, when its link is lost, and by the autosave about once every 30 minutes (once every 30 ticks of 60 seconds).
- So a rollout loses each player's progress since that player's last save.

<!-- Source: src/rom24/pyom.py, on_signal (sets comm.done only); src/rom24/update.py, char_update autosave (descriptor % 30 == save_number); merc.PULSE_TICK. -->

### 11. Extra descriptions follow the area files

- An object's file holds only its own extra descriptions. Those of its area index are read from the area, as in stock, so a fix to an area's text shows on every object at once.
- The old files held a copy of the index's. The converter takes it off when it can tell the copy from the object's own ones: by the keywords, and by the texts too when own ones come first. Where it cannot tell, it keeps them all, so such an object may show an outdated text.

<!-- Source: tools/convert_players.py, own_extra_descr; src/packs/core/commands/do_look.py. -->

### 12. Wave 5 changes players and immortals can see

- **A shared object id becomes two objects.** Two pfiles can hold the same object id (for example, a dupe left by a crash). Each character now gets its own object, as in stock: stock's fread_obj makes a new object for each pfile (save.c). The second character to log in gets a copy with a new id. So a crash dupe becomes two real items. Look for the INFO copy lines in section 3.
- **Player-set text prints as typed.** See section 5. Old `[[` and `]]` escapes show doubled.
- **`sockets` hides waiting characters it should not see.** A character at the password or break-connect prompt is now checked with stock's can_see, read from that character's saved pfile (act_wiz.c do_sockets 4059-4061). So a waiting character can be left out of the list: one who is wizinvis above the viewer's level; one who is incognito above it while in another room than the viewer; one who is invisible or hidden when the viewer cannot see that; or, on a chance roll, one who is sneaking.
- **Some mob containers refill less often.** A P reset (put an object in a container) is now skipped when the reset before it failed and the container is not lying in a room, for example one a mob carries. Stock does the same (db.c 1340-1348).
- **The lost-link line lands on its own line.** When a player's link drops, others in the room see "<name> has lost <his/her> link." on a new line, as in stock (comm.c 733 and 1471-1476). Before, it could be glued to the end of their prompt.
- **A stalled or flooded client is closed at 32000 characters (changed in wave 6).** When a connection's waiting output would reach 32000 characters, the server closes it, as stock does (comm.c write_to_buffer 1481-1489). The count is everything still waiting to be sent, plus the new text. So it covers a client that stops reading while output keeps coming, and one pass that makes too much output. The character goes link-dead, and the room sees "<name> has lost <his/her> link." The log gets the ERROR line `Buffer overflow. Closing.` (section 3). A player is not saved at this close, as in stock (close_socket does not save). The character stays in the game link-dead and saves as usual later, for example when the idle auto-quit runs. Telnet replies are never measured and never refused, but once queued they count toward the next game text's 32000 close. Paged text (help, `who`, `inventory`, `owhere`) goes out one page at a time, so it stays far below the cap. A player who set `scroll 0` gets a whole list at once. A list stock builds in a BUFFER (help, `who`, `whois`, `inventory`, the objects `look` shows in a room, `look in`, the inventory the peek skill shows when you look at a character, `owhere`, `mwhere`, `ban`, locate object, `play list`, `spells`, `skills`, `replay`, `note +`) now stops at 16384 characters, as stock's does (recycle.c add_buf; changed in wave 6, Task 1b). The cut falls between whole lines (or whole pieces of a line), the rest is dropped, and the log gets the ERROR line `buffer overflow past size <n>` (section 3). The link stays open, so such a list no longer reaches the 32000 close.
- **High descriptor numbers work.** The server keeps accepting, reading and writing when a connection's descriptor number is 1024 or more.
- **A lost connection keeps its descriptor number until the game closes it (changed in wave 6).** When a player hangs up, the server now keeps the connection's socket open until the next input pass closes it, at most one pulse (a quarter second) later, as stock does (comm.c close_socket 1022). Before, the socket closed at once, so for that moment a new connection could get the same descriptor number while the old one was still listed. Only `sockets` and `disconnect <n>` could see it. Now no two listed connections share a number. The connection still counts toward the connection limit until it closes.
- No configuration change is needed. `PYROM_DOC_DIR` and `PYROM_AREA_DIR` are new and optional (see "Configuration").

<!-- Source: src/rom24/handler_pc.py, _load_pfile_object; src/rom24/handler_item.py, Items.load_inventory; src/packs/core/commands/do_sockets.py (CharDummy.pfile_view and can_see); src/rom24/db.py, p_reset (the direct holder, not in_room); src/rom24/comm.py, close_lost_socket (the input pass) and pyom.on_disconnect; src/rom24/miniboa/telnet.py (the send queue); src/rom24/miniboa/asyncio.py, wait_fds. Wave 6: src/rom24/comm.py, OUTPUT_CAP, write_to_buffer, _overflow and page_to_char (scroll 0 sends all at once); tests/gameplay/test_wave6_output_cap.py; src/rom24/game_utils.py, Buffer (Task 1b, the 16384 cut); tests/gameplay/test_wave6_buffer_cap.py; src/rom24/pyom.py, keep_inactive, and src/rom24/miniboa/asyncio.py, TelnetServer.poll and _not_open (Task 2, the socket lifetime and POLLNVAL); tests/gameplay/test_wave6_socket_lifetime.py. -->

## Accessing the MUD

### Telnet Access

```bash
# Production
telnet 192.168.0.20 1337
# or
telnet pyrom.bubtaylor.com 1337

# Staging
telnet 192.168.0.20 1338
# or
telnet pyrom-staging.bubtaylor.com 1338

# Development
telnet 192.168.0.20 1339
# or
telnet pyrom-dev.bubtaylor.com 1339
```

## Monitoring

### Check Deployment Status

```bash
# Production
kubectl get all,pvc,ingress -n pyrom-prod

# Staging
kubectl get all,pvc,ingress -n pyrom-staging

# Development
kubectl get all,pvc,ingress -n pyrom-dev
```

### View Logs

```bash
# Production logs
kubectl logs -n pyrom-prod deployment/pyrom-deployment -f

# Staging logs
kubectl logs -n pyrom-staging deployment/pyrom-deployment -f

# Development logs
kubectl logs -n pyrom-dev deployment/pyrom-deployment -f
```

## Comparison with KBK

| Feature              | KBK                    | Pyrom                  |
|----------------------|------------------------|------------------------|
| Language             | C                      | Python 3.12            |
| Package Manager      | make/gcc               | UV                     |
| Default Port         | 8989                   | 1337                   |
| Prod Port            | 8989                   | 1337                   |
| Staging Port         | 8988                   | 1338                   |
| Dev Port             | 8987                   | 1339                   |
| Storage Volumes      | 3 (player/sys/data)    | 3 (player/world/system)|
| Health Check         | TCP + HTTP             | TCP                    |
| Special Features     | GDB debugging          | Tilt live reload (dev) |

## Next Steps

1. **Set up CI/CD**: Create GitHub Actions workflow for automated builds
2. **Add monitoring**: Integrate Prometheus metrics
3. **Configure backups**: Set up automated PVC backups
4. **DNS configuration**: Add DNS entries for hostnames
5. **NAT forwarding**: Configure router to forward ports 1337-1339

## Troubleshooting

See [k8s/README.md](k8s/README.md) for detailed troubleshooting steps.

## Notes

- Pyrom uses the same GitOps approach as KBK
- All configuration is version-controlled
- ArgoCD automatically syncs changes from the repository
- Persistent storage ensures data survives pod restarts and redeployments


## Homelab routing — current state and TODO (2026-08-12)

**Live now (MetalLB LoadBalancer per env):**
- prod: `192.168.0.42:1337` → `pyrom.bubtaylor.com`
- dev:  `192.168.0.43:1337` → `dev-pyrom.bubtaylor.com`

Each env's `pyrom-service` is `type: LoadBalancer` with a pinned MetalLB IP
(`k8s/overlays/<env>/pyrom-service-patch.yaml`). Works today; different from the
KBK house style (shared istio `homelab-gateway` + TCPRoute).

**Target (KBK-style shared gateway) — pending:**
The homelab publishes raw-TCP apps through the shared `homelab-gateway`
(istio, `istio-ingress` ns), config-driven from
`homelab-app-config/config.yaml` under `gateway.tcp_routes` and rendered by the
`homelab` CLI. To move pyrom onto it:

1. Add to `homelab-app-config/config.yaml` `gateway.tcp_routes` (ports 1337/1338
   are free; telnet is raw TCP so each env needs its own listener port):
   ```yaml
   - {name: pyrom-prod, listener_port: 1337, namespace: pyrom-prod, service: pyrom-service, port: 1337}
   - {name: pyrom-dev,  listener_port: 1338, namespace: pyrom-dev,  service: pyrom-service, port: 1337}
   ```
   Then render + sync via the homelab CLI so `platform-core` gets the new gateway
   listeners + TCPRoutes. Players connect to `<gateway-ip>:1337` (prod) /
   `:1338` (dev).
2. In THIS repo, revert `k8s/base/pyrom-service.yaml` to `type: ClusterIP` and
   drop the `pyrom-service-patch.yaml` MetalLB pins (the TCPRoute targets the
   ClusterIP). **Order matters:** land step 1 first, then step 2, or pyrom goes
   dark between the LB IP release and the gateway route coming up.

**TODO (revisit): decide the standard app-routing pattern.** MetalLB-LB-per-app
(own IP, any port, self-contained in the app repo) vs shared-gateway-TCPRoute
(central config, port-per-env, KBK style). Pick one convention for all telnet/TCP
apps and document it so new apps don't each choose differently.

### Routing reality (2026-08-12, clarified)
External path is: AWS wildcard DNS `*.bubtaylor.com` -> home public IP -> WAN
router forwards TCP **1337-1339, 8987-8989, 443, 80** -> MetalLB IP **192.168.0.20**
(the shared istio gateway) -> gateway listeners/TCPRoutes + internal DNS route to
the service. So **ports 1337/1338 are already forwarded to the gateway** — the
only missing piece for external telnet is the gateway listeners + TCPRoutes for
pyrom (the config.yaml `gateway.tcp_routes` render above). No AWS change needed.
MetalLB-LB-per-env (`.42/.43`) is LAN-only and does NOT traverse the gateway,
which is why `pyrom.bubtaylor.com:1337` fails externally today.

### Image auto-update (wired)
ArgoCD Image Updater (v0.15.2, argocd ns) watches `bubthegreat/pyrom`, pinned to
the `0.0.x` line (alphas allowed) via the annotations on the pyrom ApplicationSet,
ArgoCD write-back (no git creds). Overlays pin the baseline tag (`0.0.1-alpha2`).
Release flow: bump `version` in pyproject.toml, `make build`, tag+push
`bubthegreat/pyrom:<version>`; the updater rolls pods to the new 0.0.x tag.

## Discord error and lifecycle notices

The server posts swallowed exceptions and boot / shutdown / crash-recovery
notices to a Discord webhook. It is off unless the webhook is configured.

Create the webhook in Discord (Channel settings → Integrations → Webhooks), then
store its URL as a Secret in each namespace. Never commit the URL.

    kubectl -n pyrom-prod create secret generic pyrom-discord \
      --from-literal=webhook-url='https://discord.com/api/webhooks/...'
    kubectl -n pyrom-dev create secret generic pyrom-discord \
      --from-literal=webhook-url='https://discord.com/api/webhooks/...'
    kubectl -n pyrom-prod rollout restart deployment/pyrom-deployment

Each environment can point at its own channel. `PYROM_ENV` (from the overlay
ConfigMap) labels every message `prod` or `dev`.

What gets posted:
- Each new exception the game loop contains (player, command, room or
  subsystem/entity, traceback). Repeats of the same failure within 10 minutes
  are counted and summarized, not reposted.
- `ready` at boot, `shutting down` with the reason (SIGTERM, `shutdown by X`,
  circuit-breaker halt), and `recovered from an unclean exit` when the previous
  run crashed or was killed.

Login input is never posted. Player-typed `@everyone` / `@here` cannot ping.
