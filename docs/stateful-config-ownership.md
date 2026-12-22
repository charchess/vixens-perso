# Durable configuration ownership

Each listed workload has a retained, Git-owned PVC. BirdNET-Go keeps its existing NFS clips path and persists configuration plus `/data` through its dedicated claim. Kavita (#174) persists its SQLite database, covers and settings in a dedicated retained configuration claim; its existing TrueNAS books export is mounted read-only and stays outside Kavita's state volume.

| Workload | Claim | Durable paths |
|---|---|---|
| sabnzbd | `sabnzbd-config-pvc` | `/config` |
| radarr | `radarr-config-pvc` | `/config` |
| sonarr | `sonarr-config-pvc` | `/config` |
| prowlarr | `prowlarr-config-pvc` | `/config` |
| birdnet-go | `birdnet-go-data-pvc` | config subpath and `/data`; clips remain existing NFS |
| kavita | `kavita-config` | `/kavita/config`; `/books` is existing read-only NFS media |

This is declarative GitOps only: no manual UI patch, secret, runtime action, data copy, live cutover, or Argo handoff is included. Electra validates reconciliation/runtime after merge.
