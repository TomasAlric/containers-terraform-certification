# Homologação da instalação limpa

A central usou a política v4, uma baseline de teste por tag e um módulo sintético com `terraform_data`. A branch padrão já continha o receiver confiável quando a certificação se tornou obrigatória. As duas regras de proteção não têm bypass e exigem PR, squash, branch atualizada e os checks configurados. Não houve infraestrutura AWS, GitHub Release ou acionamento do writer de publicação.

## Primeira revisão hospedada

| Fase | Resultado observado | Evidência |
| --- | --- | --- |
| Transporte da candidata | PASS. O receiver na branch padrão verificou o PR e materializou uma ref leve vinculada ao objeto Git esperado. | [Receiver](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144655732) |
| Release Version Preview & Candidate | PASS. SemVer individual, acumulado e combinado igual a NONE para a mudança documental. | [Preview e candidata](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/job/154625835043) |
| Terraform Contract Tests | PASS. Terraform 1.6.6, 19 contratos, exemplo `init/validate`, validação do kit e exports em diretórios limpos. | [Contratos](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/job/154626418004) |
| Fresh Installation Certification | PASS. Dois cenários de instalação, idempotência e teardown com zero recursos gerenciados. | [Greenfield](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/job/154626418133) |
| Consumer Upgrade & Impact Analysis | PASS. Cinco upgrades sintéticos verificaram origem, plano antes do apply, identidades, idempotência e teardown. | [Brownfield](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/job/154626417959) |
| Terraform certification | PASS. Gate autenticou a solicitação da revisão e agregou as evidências de todos os cenários e o cleanup. | [Gate](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/job/154626736434) |
| Structured review fixtures | PASS em Terraform 1.17.3. Exercitou análise HCL e de planos, identidades obsoletas, publicação pendente, divergências e falhas parciais com fixtures. | [Revisão estruturada](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/job/154625835727) |
| Contratos modernos | PASS em Terraform 1.17.3. Source dinâmico, mocks, overrides, negativos e nove testes obrigatórios em sete JUnit. | [Fixtures modernas](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/job/154625835551) |
| Comentário | PASS. O mesmo comentário passou de pendente para aprovado, com link para a evidência, escopo e próxima ação. | [Comentário](https://github.com/TomasAlric/containers-terraform-certification/pull/1#issuecomment-7819050497) · [Reporter](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144962135) |

- Base confiável `564b826a1bb9082ac8cab13961e28348922f12bb`
- Head `e8c1947db7516f4f30c847830b7ab69170d62147`
- Merge de teste `c34fb5f9308f22acfc4a7acd6f891101e6ac0881`
- Árvore da candidata `fb0810869d010bd264578fc2c0dfd1e26dba4c0d`
- [Gate 17158212069](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/artifacts/17158212069) com digest `sha256:4e931aa25747e6bcb08ecf1c7d49d4cb8a15581b55161d527bcbb7da5585563e`
- [JUnit 17157323724](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144617139/artifacts/17157323724) com digest `sha256:f7afcd6ecd6cf6e0ff1759683d03bcfb2a5766c43fd19ec1dab1ee96d5bf0277`

Os planos Brownfield agregaram 1 criação e 3 atualizações sintéticas, 0 substituições e 0 exclusões. Os cinco cenários preservaram 10 identidades verificadas. O módulo usado para compatibilidade histórica tem uma âncora diferente em um desses cenários. Os totais são da matriz e incluem variações de fixture. O diff do PR era documental.

## Ajuste durante a homologação

O GitHub iniciou o receiver [duas](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144855732) [vezes](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50144926917) após o transporte inicial da mesma tentativa. A validação estrita do estado do run recusou essas chamadas nas transições entre jobs. A resposta da API no instante do primeiro erro extra não ficou registrada. O gate da primeira tentativa passou e a ref continuou apontando ao mesmo objeto. Os testes cobrem a identificação da tentativa atual em fila, o recebimento tardio sem nova escrita e a recusa de tentativas divergentes.

## Correção na base protegida

O [PR técnico #1](https://github.com/TomasAlric/containers-terraform-certification/pull/1) integrou a correção com os sete jobs aprovados no [novo run 50145405294](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50145405294). O checkout protegido do receiver foi atualizado pelo squash. A árvore integrada coincide com a árvore testada e a política v4 foi conferida no commit integrado.

| Identidade | Valor |
| --- | --- |
| Head revisado | `013983dbef9063ca56bcff5816a4f5540cf30609` |
| Squash protegido | `45a5c0fe5a2a101dcf37629207c362a00da57104` |
| Árvore | `a83a5f2a6096298a347042ecfc0812ddf4cac1ab` |
| Gate | [17158873556](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50145405294/artifacts/17158873556) · `sha256:7431134e6174a8fd49025e579193db2a957f44374bfaaed45cc9541bf3927dfb` |
| JUnit | [17157184529](https://github.com/TomasAlric/containers-terraform-certification/actions/runs/50145405294/artifacts/17157184529) · `sha256:14092053a7a99593a453ec947d8f70ca76ef450e0678ba461caa7722ff71ce9e` |

O PR deste relatório repete a matriz com a implementação atualizada na base protegida. Os checks e os artefatos da revisão final ficam associados ao mesmo PR.

## Limites da evidência

O resultado cobre o fluxo hospedado e os contratos offline da central. Os exercícios de publicação pendente, inconsistência e recuperação usam fixtures. A publicação supervisionada e os testes do cluster ECS vazio pertencem à integração de referência do laboratório. Para integração ECS ou EKS, consulte o [guia de adoção](adoption/module-integration.md) e o [procedimento de rollback](adoption/candidate-bootstrap.md#rollback).
