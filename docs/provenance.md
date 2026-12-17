# Source provenance

This repository uses a clean Git history with explicit synthetic fixture refs. The owners authorized use of the selected tracked sources. Existing source repository history, pull requests, tags, and releases remain at their original locations.

| Component | Reviewed source |
| --- | --- |
| Certification workflows, release library, tested exports and reference executors | [Central framework PR #45](https://github.com/TomasAlric/terraform-module-release-please-poc/pull/45), source commit `e780ea54afcb4a66e0fd00002b5732e5414da8e4` |
| Baseline and historical synthetic reference modules | Original commits `082083dc6d66c6521d28e9f3e5c0df9308f8720d` (v7.2.1 module revision as indexed in Git) and `eeb9208b5e8d863c5606db275b9d53483d69cd6b` (v6.3.0 compatibility fixture) |
| Release transition and dynamic source fixtures | [ECS stabilization #19](https://github.com/TomasAlric/containers-modules-ecs-lab/pull/19), source commit `7a186769b5f6a03c104ef36b9a473188b80b2cd6`; dynamic source from certified commit `835f175c9cb25b853ba201ef8dc38c3756dfb2e7` |
| Modern offline Terraform test fixtures | [Module test fixtures](https://github.com/TomasAlric/abc-modules-ecs-cluster/tree/f6ddc288ab53a1162a9e694e0e009bdfc3781695/experiments/modern-testing/fixtures), source commit `f6ddc288ab53a1162a9e694e0e009bdfc3781695` |

The Git-only reference and historical fixture tags in this repository identify local fixture commits. They are kept distinct from the original module tags and carry no GitHub Release. No third-party package source was vendored. Release Please, Terraform providers, and the HCL parser are installed as pinned dependencies. Each dependency retains its upstream license and notices.
