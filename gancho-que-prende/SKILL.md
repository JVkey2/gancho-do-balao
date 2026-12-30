---
name: gancho-que-prende
description: Cria o começo de um Reels que faz a pessoa esperar para ver o que vai acontecer (como a agulha quase estourando o balão). Entrega 3 ideias, o prompt da imagem, o prompt do vídeo e a fala. Use quando pedirem gancho, começo de vídeo, abertura de Reels, prender atenção ou "igual ao do balão".
---

# Gancho que prende

A pessoa fica quando vê que algo vai acontecer e ainda não aconteceu. O trabalho desta skill é criar essa espera em até 6 segundos e ligar ela ao assunto do vídeo.

## Antes de criar

Descubra o assunto do vídeo e para quem ele é. Se a pessoa já disse, não pergunte de novo. Se faltar, faça uma única pergunta com as duas coisas.

## Passo 1: três ideias

Cada ideia precisa passar nestas quatro perguntas. Se falhar em uma, troque a ideia.

1. Dá para entender o que vai acontecer em 1 segundo, sem som e sem texto?
2. O fim é inevitável, mas ainda não chegou? (algo por um fio, enchendo, rachando, caindo, encostando)
3. O primeiro quadro já mostra os dois objetos perto um do outro?
4. O que acontece no fim tem ligação com a mensagem do vídeo?

Mostre as três em uma linha cada: objeto, ameaça, o que acontece no fim, ligação com o assunto. Diga qual você escolheria e por quê. Espere a pessoa escolher.

Evite: pessoa em perigo, sangue, animal sofrendo, marca ou personagem famoso.

## Passo 2: prompt da imagem (em inglês)

O primeiro quadro do vídeo. Monte nesta ordem:

1. `Photorealistic macro photograph, real camera, vertical 9:16.`
2. Objeto principal: material, cor forte, posição no quadro.
3. A ameaça: material, direção, posição no quadro.
4. O espaço entre os dois, escrito com todas as letras: `There is a clear visible empty gap... does NOT touch`. Sem isso a imagem costuma sair com os dois já encostados.
5. Fundo escuro de uma cor só, para o objeto saltar.
6. Lente e foco: `100mm macro lens, shallow depth of field`.
7. `No hands, no text, no logo.`

## Passo 3: prompt do vídeo (em inglês)

Use a imagem como primeiro quadro. Vídeo de 8 segundos, câmera parada, sem corte. Divida em tempos:

- `0-2s`: a ameaça chega perto.
- `2-3.5s`: encosta, o objeto reage, mas `does NOT` acontece ainda.
- `3.5-4.5s`: recua. É o alívio falso, e é ele que segura a pessoa.
- `4.5-6.5s`: volta mais devagar e mais fundo.
- `At 6.5s`: acontece, rápido e com detalhe do material.

Feche com o que não pode mudar (`never bends, never changes shape`) e com o som: quase silêncio e um único som forte no fim.

## Passo 4: a fala

Só começa depois que acontece. Até 5 frases curtas, em português falado:

1. O que acabou de acontecer com quem assistiu.
2. A virada, ligada ao assunto.
3. A lição em uma frase.
4. O que fazer agora.

Não prometa nada que o vídeo não entrega. Se a cena foi feita com IA, avise para ligar o rótulo de IA na hora de postar.

## Passo 5: acertar o tempo (só quando a pessoa já tiver o vídeo)

O gerador quase nunca acerta o segundo exato. Este script acha a mudança brusca de imagem e corta o começo para ela cair no segundo certo. Precisa do Python e do ffmpeg instalados. O arquivo original não é alterado.

```
python scripts/acertar_tempo.py video.mp4 --segundo 6
```

## Como entregar

Prompts em blocos separados, prontos para copiar, e a fala por último. Nada de explicar teoria.
