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
| Production  | pyrom-prod     | 1337        | pyrom.bubtaylor.com           | WARNING   | longhorn      |
| Staging     | pyrom-staging  | 1338        | pyrom-staging.bubtaylor.com   | INFO      | longhorn      |
| Development | pyrom-dev      | 1339        | pyrom-dev.bubtaylor.com       | DEBUG     | longhorn      |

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

- **PYROM_PORT**: Server port (default: 1337)
- **PYROM_LOG_LEVEL**: Logging verbosity
  - Production: WARNING (minimal logging)
  - Staging: INFO (standard logging)
  - Development: DEBUG (verbose logging)
- **PYROM_PROXY_PROTOCOL**: Read a PROXY protocol header (v1 or v2) at the start of each new connection, so the game sees each player's real address. Bans, the logs and `sockets` use that address. Default: off. Accepted values: `1`, `true`, `yes`.
  - Never set the variable before the route sends headers. While it is on, the game closes any connection that sends no well-formed header within 5 seconds, so every player would be locked out.
  - Turn it on with PROXY v1 (the text header) at the route. First turn on v1 at the TCP route (the proxy in front of the game). Then set `PYROM_PROXY_PROTOCOL=1` and restart the game. Until the restart, the header reaches the name prompt as a bad name ("Illegal name, try another."), and the player types the name again. Once the setting is on, the route may move to v2.
  - Do not start with v2 at the route while the setting is off. A v2 header begins with an empty line, and an empty first line ends the connection at the name prompt (stock does the same), so every player is locked out. If the route can only send v2, switch the route and the setting together, in one short window.
  - While the setting is on, only the proxy may reach the game port. Any client that connects to the game directly can send its own header and claim any address, so block direct access (for example, with a network policy).
  - To turn it off with v1 at the route: unset the variable and restart, then turn PROXY off at the route. With v2 at the route, first move the route to v1 (the setting accepts v1 too), then follow the v1 steps. That path has no lockout window.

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
| Special Features     | GDB debugging          | Python hot-reload      |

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
