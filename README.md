# Containers Products · Terraform Certification

Reusable GitHub Actions, a certification gate and consumer templates for accumulated Terraform module releases. Release Please calculates SemVer and prepares one Release PR per module and target branch. Certification verifies the exact candidate tree, consumer compatibility, plan impact and cleanup. The reusable release workflow supports an authorized Release PR in a configured consumer.

## Start with the installation guide

1. Pin the central revision by Git commit SHA. Run `python3 kit/export.py central --preview --output ./shared-export` or `python3 kit/export.py module --preview --output ./module-export` to review the allowlisted contents. Use the [installation guide](docs/adoption/install.md) to export the consumer files to a new directory, review the diff against the module and configure the caller. Verify the actual workflow and check IDs in the destination repository.
2. Capture the module's authoritative stable release, Git origin, tag, commit, tree and lockfiles. Review the [brownfield setup](docs/adoption/module-integration.md) before changing the manifest or changelog.
3. Install the candidate receiver in the module's default branch under its normal review procedures. The read-only CI starts the certification and waits for the immutable candidate reference. The [receiver bootstrap guide](docs/adoption/candidate-bootstrap.md) describes installation, verification and rollback.
4. Connect the module's test executor and verify its reports before promoting the installation. Start with [module integration](docs/adoption/module-integration.md) and map the existing contract, installation, upgrade, runtime and cleanup jobs to the certification matrix.
5. Review the applicable [publication path](docs/adoption/publication-transition.md), test it with the existing protections and enable it only after approval. Keep the prior publication flow available through the migration.

The central also runs its reference suite in `certify` mode. The tag-only `reference-v0.0.1` anchors the reference contract. A separate Git ref supports historical compatibility without entering release history. The candidate receiver creates immutable refs for tests. Publication is exposed by the reusable workflow, while a consumer with a reviewed caller and authorization controls production writes.

The module owns its Terraform code, tests, supported versions, state, provider configuration, history and publication identity. A clean central install verifies the reusable components and reference suite. Runtime compatibility for a module is established in its own test environment.

## Responsibilities and trust boundaries

| Component | Responsibilities |
| --- | --- |
| Central | Pinned reusable workflows and a loader. Request and evidence schemas, preview, candidate identities, aggregate certification, policy verification and release auditing. |
| Module | Callers, reviewed installation and CI policy, published baseline, test executor and adapter, expected operations, runtime assertions and cleanup. |
| Candidate receiver | Default-branch workflow that validates the triggering CI attempt and re-reads the PR, Git merge parents, base, head and tree. Uses protected code and the scoped workflow token to create or confirm the immutable candidate ref. |
| Read-only certification | Contracts, clean installation, upgrade, plan impact, idempotency and teardown, according to the module’s matrix. Runs under the permissions and test identity reviewed for those jobs. |
| Release publisher | Revalidates the authorized Release PR, integrated tree, version, evidence and existing release objects. Performs publication and idempotent recovery within the protected Environment. |
| Maintainers | Review settings and policies, approve privileged execution where applicable and control merge and publication. |

The following journey applies to a consumer that has adopted the publisher.

```mermaid
flowchart LR
    PR["Module pull request"] --> CI["Read-only Terraform CI"]
    CI --> R["Candidate receiver on protected default branch"]
    R --> F["Immutable candidate ref"]
    F --> C["Contracts, install, upgrade and impact"]
    C --> G["Certification gate"]
    G --> H["Authorized protected integration"]
    H --> P["Accumulated Release PR"]
    P --> Q["Certify accumulated tree"]
    Q --> W["Authorized release workflow"]
    W --> T["Official tag, release and certificate"]
    T --> X["External consumer verification"]
```

The receiver evaluates the PR as Git data and runs the implementation from the protected branch. Candidate certification and publication are separate trust contexts. The publication workflow revalidates the Git objects and evidence of the approved attempt. Candidate artifacts and workflow output are input data. Release credentials belong to the protected writer Environment.

## Choose an adoption profile

| Situation | First step | Evidence before promotion |
| --- | --- | --- |
| New central installation | Review the selected tracked files and trust the exact commit in the central's default branch. Validate the reusable workflow and loader at the published SHA. | Clean clone, CI tests, exact export inventory and a module caller using the same commit pin. |
| Existing module with release history | Inventory the published stable release and prepare a preview-only caller as a separate reviewed change. | Existing releases and tags serve as the same baseline. The displayed version forecast, check identity and scope match the module. |
| Existing module using a legacy candidate workflow | Verify the trusted default-branch receiver can issue the exact immutable ref before relying on the new gate. | Exact workflow/attempt identification, rejected stale or foreign inputs, full certification and a reviewed rollback path. |
| Module using literal sources | Keep a compatible consumer and run the existing install and upgrade executor. | Correct installed commit and tree, same state and critical identities, same approved plan applied where needed, idempotency and cleanup. |
| Module considering dynamic sources | Use an immutable ref in a compatible consumer and fix the toolchain. Keep the module's supported minimum separate. | An upgrade with a functional plan change using fixed compatible inputs. Source selection alone does not replace plan or state controls. |
| Module with infrastructure or workload checks | Adapt existing environment, runtime and cleanup integrations. | Separate contract and runtime evidence, reviewed operations, state identity and a verified final inventory. |
| Production publication or change of writer trigger | Review a controlled migration and validate the exact authorized Release PR path. | Accumulated tree certification, writer and replay behavior, recovery from partial writes, rollback and external verification of the official tag. |

Check the actual workflow semantics before switching on production publication. A merge of a feature PR updates the proposal according to the installed mode. Publication follows the authorized Release PR and the reviewed release workflow. Evaluate any change to the publication trigger separately.

## Evidence and recovery

The certification check binds results to the exact repository, policy, PR, tested tree and attempt. The gate requires each declared scenario, rejects missing or obsolete evidence and preserves the review of the same saved plan applied by the executor. The publisher records certificate provenance and verifies existing tag and release objects before continuing a partial publication. Use the [audit and recovery guide](docs/adoption/publication-transition.md) when the final inventory or publication diverges.

Run the [validation workflow](docs/validation.md) or start with the [generic example](examples/README.md) from a clean checkout. The [hosted certification report](docs/certification-evidence.md) records the workflow outcomes, software versions, commit, tree and proof scope. Passing offline tests establishes the central contracts and fixtures. Cloud runtime and publication at a module are verified by that module's authorized workflows.

Source provenance and dependency notes are recorded in [provenance](docs/provenance.md).
