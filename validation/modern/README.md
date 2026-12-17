# Contratos Terraform 1.17 sem AWS

Use Terraform **1.17.3**, Python 3 e Git. Escolha um diretório vazio para os relatórios.

```bash
validation/modern/run.sh "$RUNNER_TEMP/terraform-modern-junit"
```

Fora do runner, substitua `$RUNNER_TEMP/terraform-modern-junit` por um diretório vazio de sua escolha. O binário padrão vem do `PATH`. Use `--terraform /caminho/terraform` para indicar outro binário e `--provider-dir /caminho/mirror` para usar um mirror local. Sem mirror, o init da fixture AWS baixa o provider **6.64.0** do Terraform Registry e verifica o lockfile.

| Relatórios | Casos obrigatórios | Cobertura |
| --- | --- | --- |
| `aws-plan.xml` | `plan_topology` | Provider AWS simulado, valores conhecidos no plano e mocks de recursos e dados |
| `aws-overrides.xml` | `apply_isolated_overrides` | Overrides de recursos, dados e módulos com apply simulado |
| `cross-variable.xml` | `accept_boundary`, `reject_below_minimum`, `reject_above_maximum` | Validação entre variáveis e `expect_failures` |
| `fresh_sha.xml`, `tag_rc.xml`, `sha_sha.xml`, `tag_sha_upgrade.xml` | `candidate_source` em cada relatório | Source dinâmico, identidade Git, state local, troca exclusiva da referência e idempotência |

O runner confere os sete relatórios e os nove casos, incluindo o nome da suíte, os totais e a ausência de casos ignorados, erros ou falhas. Os XMLs só são copiados após a validação completa.

O módulo da fixture dinâmica usa `terraform_data` em um repositório Git temporário acessível apenas por `file://`. A fixture AWS usa o alias simulado `aws.sandbox`. A execução isola o ambiente do Terraform de configurações de usuário e credenciais AWS e GitHub. O runner não publica tags, atualiza PRs, provisiona AWS ou executa o pipeline de release.

## Origem dos casos

- Source dinâmico e verificador JUnit adaptados de `fixtures/dynamic/` e `scripts/check_junit.py` do [laboratório ECS em 835f175](https://github.com/TomasAlric/containers-modules-ecs-lab/tree/835f175c9cb25b853ba201ef8dc38c3756dfb2e7). A adaptação muda a localização do verificador e aceita o executável informado pelo runner.
- Fixtures AWS e validação copiadas de `experiments/modern-testing/fixtures/aws` e `cross-variable` do [experimento em f6ddc28](https://github.com/TomasAlric/abc-modules-ecs-cluster/tree/f6ddc288ab53a1162a9e694e0e009bdfc3781695). O runner reaproveita a verificação dos bindings do alias simulado.
