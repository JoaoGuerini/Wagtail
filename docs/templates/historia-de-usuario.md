## US-NNN — Título da história

**Como** [perfil], **quero** [ação], **para** [benefício].

**Requisito de origem:** RF-NN **Prioridade:** Essencial | Importante | Desejável **Tamanho:** XS | S | M | L

### Critérios de aceite

```gherkin
Dado   [contexto]
Quando [ação]
Então  [resultado esperado]

Dado   [contexto de exceção]
Quando [ação]
Então  [como o sistema reage]
```

### Checklist (Definition of Done)

- [ ] Requisito de origem identificado e rastreável (RF-NN)
- [ ] Ao menos um cenário de exceção nos critérios de aceite
- [ ] Prioridade definida com o cliente
- [ ] Label de tipo e tamanho aplicada na issue
- [ ] Revisada por outro integrante do grupo

/label ~"workflow::Opened" ~"type::Documentation"
