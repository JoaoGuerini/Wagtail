# Telas Públicas, Boas-vindas, Cadastro e Login (`ML3 - FLUXO - SD`)

Documentação das telas da seção **`01 · Boas-vindas, Cadastro e Login`** no Figma, correspondentes à entrada do aplicativo (tema neutro/amarelo `#FFD85E`), apresentação dos papéis de **Tutor** e **Cuidador**, cadastro com validação de CPF e autenticação.

## 01 · Boas-vindas, Cadastro e Login (`RF-01` a `RF-07`) — 16 telas

| Grupo de telas | Identificadores no Figma | Finalidade |
|---|---|---|
| **Boas-vindas e Onboarding** | `A01`, `A02`, `A03`, `A04` | Apresentar o aplicativo e permitir escolher o perfil inicial (Tutor ou Cuidador). |
| **Cadastro com CPF** | `A05`, `A06`, `A06_ERR`, `A07`, `A07_ERR`, `A08`, `A08c` | Coletar dados pessoais, validar CPF (incluindo erro de CPF inválido/banido `A06_ERR`), senha (`A07_ERR`) e confirmar criação da conta de Tutor (`A08`) ou Cuidador (`A08c`) com aceite dos termos (`user_term_acceptances`). |
| **Login e Recuperação de Senha** | `A09`, `A10`, `A11`, `A12`, `A13` | Autenticação por e-mail/telefone e senha (`user_sessions`) e fluxo de recuperação via código único (`verification_codes`). |

| Boas-vindas (`A01`) | Escolha de perfil (`A04`) | Cadastro — CPF (`A06`) | Login (`A09`) |
|:---:|:---:|:---:|:---:|
| ![Boas-vindas](../../../img/prototipo/01_boas_vindas.png) | ![Escolha do perfil](../../../img/prototipo/02_escolha_perfil.png) | ![Cadastro CPF](../../../img/prototipo/03_cadastro_cpf.png) | ![Login](../../../img/prototipo/04_login.png) |

## Requisitos e regras associadas

* `RF-01` a `RF-07`, `RN-01`, `RN-02`, `RNF-01`, `RNF-02`, `RNF-05`.
* Para o fluxo de bloqueio de CPF banido (`BLK05`), veja também a seção `09` em [wireframes do Tutor](../tutor/README.md).

## Veja também

* [Visão geral dos wireframes](../README.md)
* [Telas do Tutor](../tutor/README.md)
* [Telas do Cuidador](../cuidador/README.md)
