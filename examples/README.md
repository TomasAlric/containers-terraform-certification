# Executar a referência de certificação

A referência em [complete](complete) usa `terraform_data`. A execução local usa o checkout do módulo como source e permite inspecionar o contrato básico sem credenciais de nuvem.

```sh
terraform -chdir=examples/complete init -backend=false
terraform -chdir=examples/complete validate
```

Para exercitar o mesmo versionamento remoto usado na certificação, rode a [fixture de source dinâmico](../docs/validation.md#source-dinâmico). Ela troca a referência Git mantendo o HCL, os inputs e o state do consumidor. O [guia de integração](../docs/adoption/module-integration.md) mapeia as responsabilidades entre a central e o módulo.
