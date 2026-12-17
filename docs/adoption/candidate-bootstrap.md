# Transporte da candidata e migração da base protegida

## Requisito da instalação

Instale o receiver na branch padrão pelo processo de revisão do repositório antes de tornar a certificação dependente dessa integração. O GitHub restringe `pull_request_target` em repositórios públicos. Use o workflow confiável de `workflow_run` da central. [Política oficial](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target#default-policy-for-pull_request_target)

## Migração proposta

```mermaid
flowchart LR
    P["PR same-repo pronto para revisão"] --> CI["Terraform CI · leitura"]
    CI --> E["workflow_run · in_progress"]
    E --> T["Writer na branch padrão · API e objetos Git"]
    T --> R["Ref imutável da candidata"]
    R --> C["Contracts + Fresh + Upgrade"]
    C --> G["Terraform certification · política v4"]
    G --> A["Integração protegida · decisão separada"]
```

O receiver usa a versão do workflow e do código na branch padrão protegida. O processo verifica pela API o ID e o caminho do workflow fonte, a tentativa corrente, o repositório, a associação a um único PR aberto e pronto e a base e head publicados. Na leitura de Git, valida os dois pais do merge sintético, a árvore, a baseline, o plano de release e a política protegida. Reconfere metadados e estado do PR antes da gravação. A ref usa as coordenadas originais e é criada somente quando ausente, com correspondência exata do objeto em reexecuções.

`in_progress` permite preparar a referência enquanto a CI aguarda e cobre reruns. O evento de CI `completed` chegaria depois da espera. O receiver aceita dados de API e Git. Ele executa código da base protegida e preserva as permissões existentes. O caminho de candidata cria apenas a ref imutável e o comentário de pendência. A publicação continua a cargo do writer de release, que usa outra autorização. Eventos da release e pushes na main continuam só atualizando apresentação para PRs abertos. [Requisitos de `workflow_run`](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_run)

O GitHub pode emitir mais de uma notificação de início para a mesma tentativa enquanto progride entre jobs dependentes. A identidade e a associação ao PR são verificadas em cada recebimento. Uma tentativa atual em fila ou em execução pode transportar a ref. Uma notificação que chega depois do término da tentativa encerra sem criar ref ou atualizar o comentário. O resultado final vem do workflow de relatório.

Uma alteração de base, head ou metadados exige nova certificação. Se a tentativa antiga, a árvore obsoleta ou o Git divergente impedir a criação, o gate continua fail-closed. Uma fila de runner que ultrapasse a espera também deixa a tentativa reprovada. Reexecute os jobs no mesmo snapshot vigente depois que o receiver estiver disponível. A capacidade de fila para o writer e a CI é um item de validação hospedada do piloto.

## Bootstrap para instalações já protegidas

- Confirme se a branch padrão já tem um writer de candidata compatível. Em instalações legadas, os gatilhos existentes de push, relatório e reconciliação atualizam candidatos e comentários previamente conhecidos, com criação desabilitada. O dispatch existente de release usa outro contrato.
- O GitHub exige o receiver `workflow_run` na branch padrão. O diff de um PR sozinho não instala esse receiver. Quando o check obrigatório depende do único writer bloqueado, o fluxo de merge atual fica circular. Preserve o check e encaminhe ao responsável pela política GitHub a decisão sobre uma via confiável de bootstrap. O fluxo de revisão precisa comprovar a proveniência da candidata e todos os cenários do gate antes de integrar uma revisão. A validação de fixtures não substitui esse check.
- Para uma instalação corporativa nova, prepare o receiver na base confiável pelo processo de instalação aprovado. Valide um PR técnico de previsão NONE, uma candidata funcional isolada e uma tentativa obsoleta no ambiente aprovado. Confira todos os checks exigidos pela matriz instalada e a autoria do comentário. A promoção ao uso obrigatório depende das aprovações do módulo.
- Registre a revisão efetiva e sua árvore. Atualize o pin do consumidor em um PR separado e reexecute sua matriz. Em um módulo que já exige o gate, verifique o processo de rotação antes de abrir o PR: o caller do PR pode carregar o pin novo enquanto a configuração confiável da base ainda exige o anterior. Use a via de atualização revisada pela governança do módulo e mantenha a verificação do pin. Preserve o modo supervisionado.

## Rollback

Reverta o receiver e os hashes vinculados à política v4 por uma mudança revisada na base protegida. Mantenha o gate, a leitura de evidência e as refs publicadas. Durante a interrupção do transporte, preserve o estado bloqueado da certificação até restabelecer um writer aprovado. Em caso de ref inconsistente, registre o objeto observado e encaminhe recuperação de governança. Uma publicação existente conserva a tag e o certificado.
