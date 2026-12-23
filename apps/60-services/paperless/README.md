# Paperless-ngx production deployment contract

Paperless-ngx runs in the `services` namespace using its own retained Valkey
volume and a dedicated tenant in the shared `postgresql-shared` CNPG cluster.

The three TrueNAS exports are pre-existing static assets and are deliberately
bound by name with empty storage classes.  The historical Paperless media
export is retained independently from the workload and must never be replaced
or dynamically provisioned:

- media: `/mnt/tank/data/documents/paperless`
- consume: `/mnt/tank/data/documents/inbox/paperless`
- export: `/mnt/tank/data/documents/exports/paperless`

Both the CNPG role projection and the runtime secret projection consume the
pre-provisioned OpenBao record `vixens/prod/apps/60-services/paperless`.