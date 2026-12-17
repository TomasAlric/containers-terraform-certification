# Validation and certification scope

The central runs two separate lanes. The reference lane uses Terraform 1.6.6 and real Git selection, planned state changes to local `terraform_data`, cleanup and the certification gate. The modern lane uses Terraform 1.17.3, mocks and structured plan fixtures. The Actions runs provide the source of truth for each hosted revision.

| Capability | Validation lane | Adoption |
| --- | --- | --- |
| Immutable candidate transport and version preview | Protected receiver, same-repository attempt, commit, Git merge parents and tree | Adopt with a reviewed default-branch installation |
| Contracts, installation and consumer upgrade | Actual reference matrix, including historical migration, identity, plan policy and cleanup | Adopt per reviewed consumer matrix |
| Mock providers, resources and data sources | Pinned simulated AWS alias, overrides and no cloud resources | Adopt offline |
| Negative tests and JUnit | Strict names, counts and results in seven XML files | Adopt offline |
| Dynamic source | Immutable Git references, state lineage, identity, saved plan, idempotence and cleanup | Pilot with a compatible Terraform caller |
| Contract and plan summaries | Isolated reader fixtures. Distinct statuses for changes and unresolved data | Adopt for reviewer presentation |
| Published, pending and partial states | Deterministic observation, mismatch and recovery fixtures | Adopt phases independently |
| Stale evidence and recovery | Exact run, attempt, metadata and tree. Replay and partial-failure fixture tests | Adopt with explicit recovery ownership |
| AWS or workload runtime | Required only when the installed consumer matrix declares it | Pilot in the approved environment |
| Post-merge automatic publication | Authorization design and isolated fixtures | Defer until explicitly approved |

## Source dinâmico

The [modern suite](../validation/modern/README.md) reuses a local Git fixture with an unchanged root configuration and an exact reference input. It checks the actual fetched SHA and tree, preserves state and identity and applies the saved binary plan. Run it offline with Terraform 1.17.3 and `validation/modern/run.sh <empty-junit-directory>`.

For existing module consumers, maintain the minimum supported Terraform separately from the version used to run the certification suite. The reference contracts continue to run on 1.6.6. The caller can retain a literal source when the existing compatibility contract requires it.
