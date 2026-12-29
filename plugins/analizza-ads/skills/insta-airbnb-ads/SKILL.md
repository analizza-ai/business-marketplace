---
name: insta-airbnb-ads
description: Cria e publica um anúncio pago no Instagram para uma casa do Airbnb a partir do link do anúncio, sem aparecer no perfil. Busca fotos, preços e datas, monta as artes, publica na Meta e acompanha os números. Usar em "anunciar meu Airbnb", "anúncio da casa no Instagram" ou "insta-airbnb-ads".
---

# insta-airbnb-ads

Do link do Airbnb ao anúncio no ar: lê o anúncio, escolhe as melhores fotos, monta o carrossel, publica pela Meta e acompanha. O post é criado dentro do Gerenciador de Anúncios, então **não aparece na grade do perfil**. Nunca usar "Turbinar" nem publicar o post antes.

Escrever em português do Brasil, curto e simples.

## 1. Link do Airbnb (obrigatório)

O link vem junto do pedido, no formato `https://www.airbnb.com.br/rooms/NÚMERO`. Sem link, pedir e parar aqui. Link curto ou de compartilhamento: abrir e usar o endereço final. Guardar só até o número, sem os parâmetros.

As fotos precisam ser do anúncio da própria pessoa ou de quem autorizou. Se isso não estiver claro, perguntar.

## 2. Buscar as referências

Abrir o link no Chrome da pessoa (Claude in Chrome) e anotar:

- nome, cidade e praia ou bairro, distância do mar ou do centro;
- hóspedes no máximo, quartos, camas, banheiros;
- destaques: piscina, churrasqueira, ar, quintal, vagas, Wi-Fi, pets;
- nota e número de avaliações (com poucas avaliações ou nota baixa, não usar na arte);
- regras que mudam a oferta, como mínimo de noites.

**Datas e preços:** olhar feriados e fins de semana dos próximos meses. Para cada data, abrir `?check_in=AAAA-MM-DD&check_out=AAAA-MM-DD&adults=N` e ler o **total** na tela. Usar em N a **lotação máxima** da casa, salvo se a pessoa pedir outra. Data indisponível fica fora. Nunca calcular nem estimar preço.

## 3. Olhar as fotos

Abrir todas as fotos do anúncio e olhar uma a uma. Montar uma sugestão para cada arte e de 2 a 4 candidatas a capa. Critérios: luz do dia, boa resolução, ambiente arrumado, sem pessoas, e espaço calmo para o texto.

| Arte | Sugestão |
| --- | --- |
| Capa | a mais forte da casa: piscina, vista, fachada ou área externa |
| 2 | o segundo motivo para alugar: churrasqueira, varanda, sala |
| 3 | o melhor quarto, de preferência com ar visível |
| 4, datas | outra foto da área externa, diferente da capa |

## 4. Perguntas, depois de ler o anúncio

Primeiro contar em 3 ou 4 linhas o que encontrou: a casa, os pontos fortes, as datas livres com os totais e qualquer coisa estranha (preço que varia, nota baixa, informação que não bate com as fotos). Depois perguntar com o cartão de perguntas (AskUserQuestion), no máximo 4 por vez. As opções saem **do anúncio lido**, com a recomendada em primeiro. Não perguntar o que já está claro.

**Bloco 1, o anúncio:**
1. **Qual é a foto principal (capa)?** De 2 a 4 candidatas, descritas de modo que a pessoa reconheça ("piscina vista da varanda"). Se der, mandar antes uma imagem com as candidatas numeradas.
2. **Qual é o destaque principal?** O motivo para alugar que vira o título: ocasião (Carnaval), piscina, perto do mar, casa para grupos.
3. **Quais datas anunciar?** As livres que encontrou, com os totais. Várias respostas.
4. **Que outros pontos mostrar?** Churrasqueira, quartos com ar, pets, vagas, Wi-Fi. Várias respostas; viram as imagens 2 e 3.

**Bloco 2, a campanha:**
1. **Qual o valor diário máximo?** Mínimo da Meta, R$ 10, R$ 20, R$ 50. É um teto: nunca passar dele.
2. **Quer acompanhar os números diariamente?** Todo dia às 11h; todo dia em outro horário; só um resumo no fim; não.
3. **Até quando o anúncio roda?** 7 dias, 14 dias, até a véspera da data principal.
4. **De onde vêm os hóspedes?** Sugerir as cidades grandes a até 3 ou 4 horas de carro. Várias respostas.

**Perguntar também, só quando fizer diferença:**
- para quantas pessoas é o preço, se o total mudar com o número de hóspedes (padrão: lotação máxima);
- se o preço aparece na arte ou só as datas;
- para quem é a casa: famílias, casais, grupos de amigos;
- qual perfil do Instagram assina, se houver mais de um;
- se há algo que não deve aparecer: um ambiente, uma regra, o endereço;
- o que houver de contraditório ou faltando no anúncio.

Se a pessoa disser "escolhe você", seguir com as recomendadas e contar quais foram. Isso não vale para o valor diário máximo, que é sempre dela. Se o mínimo da Meta passar do teto, parar e perguntar.

## 5. Criar as artes

Para ter os arquivos, nesta ordem:
1. pedir os originais, se a pessoa tiver fácil (qualidade melhor);
2. abrir cada foto em tamanho grande no navegador e capturar a tela. Se não couber inteira, capturar em partes e juntar com Pillow, com 1080 px ou mais de largura. Conferir se as emendas não aparecem.

Não alterar a casa: nada de apagar defeitos, trocar o céu ou criar ambientes. Só corte, sombra e texto.

Copiar `references/exemplo.json`, preencher e rodar:

```bash
python3 scripts/gerar_artes.py anuncio.json saida
```

Os caminhos são relativos à pasta desta skill; os das fotos, à pasta do JSON. O script gera:
- o carrossel em **1080x1080**. O Instagram corta o carrossel em quadrado, mesmo quando a prévia da Meta mostra 4:5;
- `stories.jpg` e `reels.jpg` em 1080x1920, com o texto fora das áreas que o app cobre;
- `conferencia.jpg`, com tudo lado a lado.

Regras do texto:
- capa: a ocasião e o lugar ("Carnaval / em Camburi"), a data e uma linha com lotação e distância do mar;
- uma ideia por imagem, título de até duas linhas;
- datas: de 1 a 4 linhas, com nome, período, noites e total;
- rodapé: "Total para até N pessoas no Airbnb em DD/MM. Sujeito a alteração.";
- `foco` ajusta o corte da foto (`"50% 30%"` mostra mais o alto);
- `texto` (`topo` ou `base`) coloca o título na parte mais calma da foto;
- trocar `cor_fundo` e `cor_sombra` por um tom escuro que combine com as fotos.

A fonte é Montserrat; sem ela instalada, instalar antes ou avisar que a fonte muda. Se o script não puder rodar, refazer o mesmo layout com a ferramenta de imagem disponível.

**Abrir `conferencia.jpg` e olhar:** texto cortado, palavra sozinha na linha, título sobre área clara, foto borrada, preço ou data errados. Corrigir antes de mostrar.

## 6. Aprovação

Mostrar à pessoa as artes, o texto do post, o público e o total (valor por dia x dias, mais impostos). Só montar o anúncio com o ok dela.

Modelo do texto: "[Ocasião] em [lugar] com [3 destaques]. Casa inteira para até N pessoas, a X do mar. [Data]: R$ total (N noites, até N pessoas). Veja as fotos e reserve pelo Airbnb."

## 7. Publicar na Meta

No Chrome da pessoa, em adsmanager.facebook.com. Senha, cartão e dados de pagamento são sempre digitados por ela. Na primeira vez, conferir se a conta está em Brasil, real (BRL) e horário de São Paulo: é difícil mudar depois.

**Campanha:** Tráfego. O Airbnb não aceita pixel, então a Meta não mede reservas e a campanha de Vendas não serve.

**Conjunto:**
- meta: visualizações da página de destino;
- orçamento diário dentro do teto, com data de fim;
- posicionamento manual, só Instagram;
- cidades de origem dos hóspedes com raio, idade de 28 a 60 como sugestão;
- interesses: (Airbnb OU Booking.com) E, em "restringir público", Praias ou o tipo de destino. Conferir se nenhum entrou por engano.

**Anúncio:**
- criar **do zero** pelo menu "..." do conjunto, "Criar anúncio". Não duplicar;
- perfil do Instagram escolhido, formato carrossel;
- imagens na ordem, título curto e link do Airbnb em cada cartão ("Aplicar a todos os cartões" serve para o link);
- botão "Ver detalhes";
- Parâmetros de URL: `check_in=...&check_out=...&adults=N`, com a data principal e a lotação máxima, para abrir com o mesmo preço da arte;
- em "Editar posicionamento", trocar o cartão 1 de Stories por `stories.jpg` e o de Reels por `reels.jpg`;
- desligar mídia única, colagem, vídeo, coleção e "Anúncios com vários anunciantes".

Antes de publicar, confirmar em uma mensagem: valor por dia, período, total com impostos, perfil e meio de pagamento. Publicar só com um "sim" para isso.

## 8. Conferir e entregar o link

A análise costuma levar de minutos a horas (até 24h). Se demorar, agendar uma checagem e dizer o horário.

Quando aprovar:
1. selecionar o anúncio, Prévia, compartilhar, "Post do Instagram com comentários" (só aparece depois da aprovação);
2. passar **todas** as imagens e ver se estão inteiras;
3. conferir se o botão abre a casa certa, com datas, hóspedes e **preço iguais aos da arte**;
4. mandar o link `https://www.instagram.com/p/...` e explicar que só o público e quem tiver o link veem;
5. se a pessoa quiser ver no app, usar "Anúncio do feed: enviar notificação ao Instagram".

Dizer a situação real: "Em análise", "Preparando" (aprovado, ainda sem circular) ou "Ativo".

## 9. Acompanhamento

**Todo dia:** ver se já existe uma tarefa para esse anúncio e, se não, agendar uma no horário escolhido, que precisa do computador com o Chrome aberto. A instrução deve levar conta, campanha, anúncio, links do post e do Airbnb, orçamento, data de fim e datas e preços anunciados. Em cada relatório, só leitura:
- ontem e acumulado: gasto, alcance, impressões, cliques no link, CTR, visualizações da página e custo por visualização ("Últimos 30 dias" não inclui hoje);
- se as datas anunciadas continuam livres e com o mesmo preço no Airbnb;
- uma frase com a situação, uma tabela pequena e uma sugestão, se houver;
- nenhum número estimado, nenhuma mudança sem ok;
- resumo final no dia seguinte ao fim, avisando que a tarefa pode ser desligada.

**Só no fim:** agendar um resumo único. **Não:** não agendar nada.

Reservas e mensagens ficam no Airbnb e não aparecem na Meta.

## Problemas conhecidos

- **Erro #1443121 (falta a Página do Facebook):** aparece ao editar ou duplicar um anúncio publicado sem Página ligada. Criar outro do zero no mesmo conjunto com a correção, esperar a aprovação e só então desligar o antigo. O orçamento é do conjunto, então o gasto não dobra.
- **Abrir o editor de um anúncio publicado** pode criar uma edição pendente falsa. Descartar, sem publicar, depois de ver que só há itens desta tarefa.
- **Upload:** o campo de arquivo só existe depois de clicar em "Carregar". Se não der, mandar os arquivos para a pessoa subir; depois ficam em "Imagens da conta".
- **Botões mudam de lugar:** capturar a tela antes de clicar em Prévia, Publicar ou nos botões de ligar e desligar. Evitar Esc no editor.

## Regras

- Nunca passar do valor diário máximo. Aumento só com ok, depois de ver os números.
- Não pausar nem mudar anúncio ativo sem ok. Exceção: desligar a versão antiga quando a correção pedida for aprovada, avisando.
- Se uma data anunciada for reservada ou o preço mudar, avisar e propor a arte nova.
- Só usar fotos, preços e características reais. Não prometer reservas.
