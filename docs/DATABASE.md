# Database Documentation

- Last audited: 2026-12-18

## Status: Not applicable

The current repository contains no application database, schema, ORM models, migrations, database connection configuration, or persistent service-side data store.

The sample task tracker stores tasks in an in-memory Python list. Its state is process-local and is not persisted. This is an intentional limitation of the evaluation fixture, not a production persistence implementation.

## Future changes

If persistence is added to the sample fixture or product scope:
- Identify the actual database technology and supported version.
- Document tables/collections, fields, types, keys, relationships, indexes, constraints, and migrations.
- Include a Mermaid ER diagram where applicable.
- Document seed data and safe backup/recovery procedures.
- Never include credentials or secret connection strings.
