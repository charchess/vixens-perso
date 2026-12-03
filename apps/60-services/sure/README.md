# Sure deployment contract

This directory stages the Sure workload for later orchestration. It does **not**
register an Argo CD `Application`, move a release pointer, or create an OpenBao
record. Those are separate reviewed activation steps.

## Runtime topology

- Namespace: `finance`
- Database: distinct `sure` role and database in CNPG cluster `postgresql-shared`
- Queue/cache: one persistent, password-protected Valkey Deployment (`sure-valkey`)
  with AOF enabled and the `storage-rwo-retain` class
- Application release: official `we-promise/sure` chart `2026.11.30`
- Public endpoint to activate: `https://sure.truxonline.com`

## OpenBao record schema

Both CNPG role provisioning and the application ExternalSecret consume the
single record `vixens/prod/apps/60-services/sure`. Provision it only through
approved secret custody. Required fields are:

- `postgresql-password`: password for the CNPG `sure` DatabaseRole;
- `DATABASE_URL`: URL for that same role/database via
  `postgresql-shared-rw.databases.svc.cluster.local:5432/sure`;
- `REDIS_PASSWORD`: Valkey password;
- `SECRET_KEY_BASE`;
- `ACTIVE_RECORD_ENCRYPTION_PRIMARY_KEY`;
- `ACTIVE_RECORD_ENCRYPTION_DETERMINISTIC_KEY`;
- `ACTIVE_RECORD_ENCRYPTION_KEY_DERIVATION_SALT`.

## Database-tenant boundary

`database/overlays/prod` is owned by Sure/Perso. It creates only Sure's
`DatabaseRole`, `Database`, and role-password projection in the `databases`
namespace; it never creates or modifies the shared CNPG `Cluster`.

At activation, this overlay must be reconciled through a dedicated
`shared-databases` Argo Project/Application restricted to `Database`,
`DatabaseRole`, and `ExternalSecret` in `databases`. That root registration is
intentionally not staged here: it is a separate platform-security handoff.

No value belongs in this repository.
