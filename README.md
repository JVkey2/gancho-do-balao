# O gancho do balão

![A agulha encostando no balão até ele estourar](img/balao.gif)

Os prompts exatos que eu usei no Reels, e uma skill de Claude que cria um gancho desse tipo para o **seu** assunto.

## 1. Os prompts

Gere a imagem primeiro. Depois use essa imagem como primeiro quadro do vídeo. Eu usei o Higgsfield, mas qualquer gerador que aceite imagem inicial serve.

**A imagem**

```text
Photorealistic macro photograph, real camera, vertical 9:16. A fully inflated glossy orange latex balloon enters from the right side and fills the right half of the frame, its round edge near the center. From the left, one thin polished steel sewing needle points horizontally at the balloon. There is a clear visible empty gap between the sharp needle tip and the balloon: the needle does NOT touch the balloon, the balloon surface is perfectly smooth and intact. The needle is perfectly straight, thin, tapering to a very fine point. Realistic translucent latex with fine texture, soft window-shaped softbox reflection, tiny dust specks. Dark navy blue, almost black background with faint blue haze, cool blue rim light on the needle and balloon edge. 100mm macro lens, shallow depth of field, needle tip and nearest balloon surface in sharp focus. Empty dark space at the top. No hands, no text, no logo.
```

**O ajuste da imagem** (minha primeira versão saiu com a agulha perto demais)

```text
Edit this photo and keep the same balloon, needle, camera, lens and lighting. Changes: 1) slide the needle to the left so its sharp tip is at about 25% of the frame width, leaving a wide empty dark gap between the tip and the balloon. 2) Remove the dark crease and the thin orange scratch on the left edge of the balloon: the latex there must be perfectly smooth, round and intact. 3) Remove the small flame reflection inside the window highlight. 4) Make the background a deep dark navy blue with a faint blue haze. The needle stays thin, straight, steel, horizontal, with a very sharp tip. Photorealistic.
```

**O vídeo**

```text
Single continuous locked-off macro shot, real camera footage, no cuts, extremely slow push-in. 0-2s: the straight rigid steel needle glides steadily to the right toward the orange latex balloon. 2-3.5s: the sharp tip touches the balloon and the latex dents inward in a smooth dimple, stretching under pressure, the balloon trembles slightly but does NOT pop. 3.5-4.5s: the needle pulls back a little and the dimple springs back to a smooth round surface. 4.5-6.5s: the needle advances again, slower, pressing a deeper dimple, latex stretched to the limit, trembling. At 6.5s: the balloon suddenly bursts in high-speed slow motion, the latex rips open from the needle tip and torn orange rubber shreds fly toward the camera, leaving only the dark navy background and the still needle. The needle never bends, never changes shape and stays horizontal. Realistic latex physics, photorealistic. No hands, no text. Audio: near silence, faint rubber squeak under pressure, then one loud sharp balloon pop. No music, no voice.
```

Quer trocar o balão por outra coisa? Mantenha os tempos do prompt do vídeo. O recuo entre 3,5 e 4,5 segundos é o que faz a pessoa esperar.

## 2. A skill

Você diz o assunto do vídeo e ela devolve três ideias de gancho, os prompts prontos e a fala.

**No Claude (site ou aplicativo)**

1. Baixe este repositório em **Code > Download ZIP** e extraia.
2. Compacte só a pasta `gancho-que-prende` em um arquivo .zip.
3. No Claude, abra as configurações de skills e envie esse .zip.

**No Claude Code**

Copie a pasta `gancho-que-prende` para `.claude/skills/` dentro da sua pasta de usuário e abra uma conversa nova.

Depois é só pedir:

> Cria um gancho que prende para um vídeo sobre [seu assunto], para [seu público].

## 3. E o resto do vídeo?

O gancho segura os primeiros segundos. Cortar as pausas, colocar legenda e animar o que vem depois é outro trabalho, e para isso eu vendo o **Editor de Reels**: skills que fazem essa edição com você dentro do Claude. Custa R$ 47, com 30 dias de garantia.

[Conhecer o Editor de Reels](https://fehu-track.vercel.app/l/kitbalao)

---

Feito por João Victor, [@ojoaovictor.ia](https://instagram.com/ojoaovictor.ia). As imagens foram geradas com IA. Uso livre, licença MIT.
