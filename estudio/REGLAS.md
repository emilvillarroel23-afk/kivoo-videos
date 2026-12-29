# Reglas del canal

- **Curiosidades de todo tipo** (animales, espacio, historia, comida, cuerpo…). "La nevera" (`h01`) no gustó: no repetir ese estilo. Los videos de antes (Luna, el interruptor de "En mi pueblo…", el ladrón) no se publican.
- **Formato de moda, con estilo propio.** Mirar qué funciona ahora y adaptar el formato, nunca copiar un video ajeno. Primero: "¿Verdad o mentira?" con cuenta atrás (`c01`). Ir variando.
- **Formato que le gusta (referencia que mandó):** situación de peligro en segunda persona ("te pasa a ti"), algo que se agota en pantalla, un "experto" que lo hace mal, pasos claros y útiles, y un final que se une con el principio. Historia, guion y dibujos siempre propios. Ejemplo: `c02` (batería de fuerza, experto del flotador de pato).
- En consejos de seguridad, solo lo que digan fuentes oficiales.
- **Historias interesantes, reales o de ficción** (lo pidió el 2026-12-26). Reales: hechos comprobados con al menos dos fuentes fiables, poner "HISTORIA REAL" en pantalla, sin inventar detalles ni frases, y sin burlarse de víctimas ni meterse con particulares. Ficción: poner "FICCIÓN" en pantalla y en la descripción, idea propia, nunca presentarla como verdad. Siempre: gancho en la primera frase, algo que se complica, giro y final redondo. Kivoo la cuenta y se mete en ella.
- **Horario por tipos:** a las 14:23 un peligro (`c02`-`c04`); a las 19:23, un día historia y al siguiente curiosidad. Las curiosidades son del tipo "lo que creías es mentira" (`c05`): desmentir algo en la primera frase, una sola idea explicada por dentro, comparaciones fáciles y un final que enlaza con el principio para que se repita. Comparar cuál funciona mejor. Si hay varios en cola, publicar solo uno por vez, el de esa hora.
- **ESTILO DEFINITIVO, para todos los videos (lo pidió el 2026-12-27 con un video de @frabyespanol; manda sobre lo anterior):** 3D de bloques con `bloques.js`, ejemplo `p08`. Kivoo es **humano**: piel, pelo amarillo liso y peinado, sudadera roja con la bombilla y la interrogación roja encima (`kivoo:1,tipo:'kivoo'`). Pelo de verdad (`peluca`), caras con ojos detallados, ropa con dibujo, interiores de ladrillo y madera (`ladrillo`, `suelo`, `losas`), colores vivos (`revelar`) y letra gorda redonda (`letras`). Copiar solo el estilo: ni personajes, ni historia, ni marca Roblox.
- **Voz definitiva: la natural 3, con pocas pausas (la eligió el 2026-12-27).** La inventó Qwen3-TTS desde una descripción; no es de nadie. Muestra en `voz_kivoo/`. Cómo: `preparar_natural.sh` (si falta `natural/`), luego `natural/env/bin/python voz_natural.py DIR 0 2` y `... 1 2` a la vez (unos 5 min por minuto de voz), `./ve/bin/python monta_voz.py DIR`, `efectos.py` y `mezcla.py`. En `voz.json`: `"pausas":0.5,"tope":0.17`. Las voces antiguas le sonaban a robot. No clonar voces de otras personas ni de otros videos.
- **DOS KIVOOS (lo aclaró el 2026-12-27, manda sobre todo lo demás):** en los videos de CURIOSIDADES (incluidos peligros y consejos, archivos `curiosidades_*`) Kivoo sigue siendo la BOMBILLA, con la animación de `s05` y su voz de siempre. El Kivoo humano en 3D de bloques es solo para las historias ("En mi pueblo", ficción, historias reales). No rehacer en 3D las curiosidades.
- **Peinados (última decisión, 2026-12-27):** todos con pelo liso y ordenado (`ordenado`), también Kivoo: AMARILLO normal, sin despeinar, con la interrogación roja. Descartados el rubio de mechones (parecía paja) y la melena azul (`melena`).
- **YouTube (lo pidió el 2026-12-27):** canal kivoo215. Subir también allí los videos que salen en TikTok, menos `video_01_tierra_frena`. Antes de subir, mirar el historial para no repetir.
- **Movimiento como en el video de @frabyespanol:** los personajes caminan (`paso`), gesticulan al hablar, y la cámara gira despacio y cambia de plano a mitad de frase (bloque de cámara al final de `draw` en `p08/escenas.js`). Comprobar que Kivoo no se salga del plano.
- **Una voz por personaje (pidió "nuevas voces" el 2026-12-28):** Kivoo, la natural 3; Vera, el alcalde y la tortuga, voces inventadas con `disena_personajes.py` (muestras en `voz_vera/`, `voz_alcalde/`, `voz_tortuga/`). En `guion.json`, `"v":"vera"`; una sola voz por escena. Al alcalde se le baja el tono (0,74) y a la tortuga se le pasa `gigante.sh`, antes de `monta_voz.py`. Ejemplo: `p10`.
- **El crush de Kivoo es Vera**, la de la floristería (idea del usuario). Tierno e inocente; puede volver a salir en otras historias.
- **Voz del usuario (la ha pedido el 2026-12-27, opción "copia"):** cuando mande su grabación, guardarla en `mi_voz/` (nunca se sube: el repositorio es público), aplicarla con `clon.py` (`preparar_clon.sh`) sobre la voz 6, enseñarle 3 versiones y esperar a que elija. Hasta entonces, voz 6. Solo su propia voz.
- **Gancho tipo referencia:** la regla imposible en la primera frase, se ve pasar en el fotograma 0, y enseguida "todos… menos yo".
- **Estilo de animación para los videos nuevos (lo pidió el 2026-12-26 con una referencia; copiar solo el estilo, nada más):** ilustración semirrealista en `ilus.js`, ejemplo `r02`. Sin bordes negros, luces y sombras suaves, plumas y pelo a trazos, fondos desenfocados, primerísimos planos con reflejos, sombras largas, cámara que se acerca despacio y subtítulos en etiqueta blanca, con lo importante en rojo. Kivoo es `kiv()` y no debe quedar tapado por la etiqueta. Hoja de prueba: `./ver.sh DIR`. Exportar con `-crf 26 -maxrate 7M -bufsize 14M`.
- **Tu cuñado en lugar del experto del flotador (lo pidió el 2026-12-26):** en los videos nuevos, el listillo que se equivoca es `cunado()`, con el rótulo "TU CUÑADO". No volver a usar al del flotador.
- **Voz elegida por el usuario: la 1** de `voces.json` (`{"modelo":"voces/kokoro-multi-lang-v1_0","motor":"kokoro","sid":29,"tono":1,"vel":1.22}`). Usarla en todos los videos nuevos, en lugar de `voz_grave`.
- **"En mi pueblo…", en 3D de bloques** (lo pidió el 2026-12-27): `bloques.js`, ejemplo `p06`. Las referencias (@thevanroblox, @gelo2mc1) son SOLO de estilo y forma: pueblo, personajes, reglas e historias siempre propios; sin la marca Roblox ni su logo. Kivoo lleva cuerpo de bloques.
- **Receta de "En mi pueblo…"** (envió el tutorial de @creatorlabs.ia el 2026-12-27: "léelo y haz lo mismo"): 1) una regla imposible que se ve ("En mi pueblo, cuando…"); 2) los vecinos uno a uno, cada uno con su manía (panadero, gato, alcalde); 3) "Todos… menos yo"; 4) Kivoo rompe la regla o descubre el secreto, casi siempre de noche; 5) un giro o la frase del principio dada la vuelta, y una pregunta al espectador. Frases cortas en primera persona, 1-2 minutos, narrador tranquilo de cuento (`vel` 1.09), pausa antes de cada chiste, un plano por frase, una sola palabra en pantalla, música bajita (`"musica":"cuento"`). El alcalde NO se desmaya y no sale el cuñado. Prueba: `./ver3.sh DIR`; fotogramas: `node tres/render3.js DIR i 4` (se salta los que ya existen: carpeta nueva para cada versión). Cámara a 15-20 para que no se corte nada en vertical.
- **No publicar:** el interruptor, la gallina (`p02`), `p03` ni `p04` (la historia del cumpleaños del alcalde no le gustó, 2026-12-27).
- **Kivoo** presenta: sale siempre y lo dice todo, moviendo la boca. Subtítulos grandes siempre.
- Voz grave: `voz.json` con `{"modelo":"voz_grave","tono":0.94,"vel":1.2}`. Comprobarla transcribiéndola.
- Gancho desde el primer fotograma, 22-32 s, y una última pregunta sin responder para que comenten.
- **Gancho más potente (lo pidió el 2026-12-27), para que se queden:** la primera frase abre una pregunta y NO cuenta el final; la acción ya ha empezado en el fotograma 0; la segunda frase reta o sorprende ("¿Tú harías lo mismo?", "Elige ahora: ¿quién ganó?", "Y anoche, alguien lo hizo"); la respuesta llega al final. Sin prometer nada que el video no dé y sin inventar datos.
- Comprobar cada dato con una búsqueda y redactarlo con exactitud.
- No le gusta: la abuela en Marte, la vaca DJ, los chistes de pompis.
- **Publicar directo, sin pedir permiso** (lo pidió el 2026-12-26), solo en la cuenta kivoo y después de pasar todas las comprobaciones. Dejar cada video en el chat, sin avisos al teléfono.

**Datos ya usados:** pulpo y sus tres corazones; Muralla China desde la Luna (mentira); plátano baya y fresa no; Cleopatra y la Gran Pirámide; Venus gira más lento que rodea el Sol (sin responder en el video: es verdad, 243 días frente a 225). Corriente de resaca (`c02`).

**Publicados:** `curiosidades_02_el_mar.mp4` y `curiosidades_03_el_ascensor.mp4` (2026-12-26), `curiosidades_05_los_dedos.mp4` (2026-12-27, 14:23), `pueblo_06_el_crush.mp4` (2026-12-27, 19:23), `curiosidades_04_la_sarten.mp4` (2026-12-28, 14:23), `pueblo_07_la_cita.mp4` (2026-12-28, 19:23), `curiosidades_06_la_tormenta.mp4` (2026-12-29, 14:23), `pueblo_08_la_tortuga.mp4` (2026-12-29, 19:23). Le encantó: seguir este formato. No publicar `c01` (¿Verdad o mentira?): nunca lo aprobó.

**En cola (si hay uno aquí, la tarea publica este en vez de hacer otro, y luego lo pasa a Publicados):**
- `curiosidades_07_el_perro.mp4` (`s07`, con `perro.js`), revisado, para el 2026-12-30 a las 14:23 de España. Descripción: "Este perro corre hacia ti 🐕 ¿Tú saldrías corriendo? 👇 #curiosidades #sabiasque #perros #consejos #kivoo" Consejos comprobados con CDC y AVMA.
- `historia_02_los_emus.mp4` (`r02`), revisado, para el 2026-12-30 a las 19:23 de España. Descripción: "Historia real: soldados con ametralladoras contra unos pájaros 🪶 ¿Quién crees que ganó? 👇 #historiareal #curiosidades #historia #animales #kivoo" Voz 1, la elegida. Publicarlo tal como está: el usuario pidió para este "otra animación más real". No rehacerlo en 3D salvo que lo pida.

Con la animación nueva: `cocina.js` (cocina, fuego, humo, medidor, pasos) y `bano.js` (mano, agua, baño, bañera). Con la antigua: funciones de dibujo comunes en `estudio/extra.js` (experto del pato, barra que se agota, equis, confeti).

Horario: 14:23 y 19:23 de España.

Peligros hechos: el mar, el ascensor, la sartén, la tormenta, el perro. El siguiente (2026-12-31, 14:23), tema nuevo; y ese día a las 19:23, una curiosidad.
Historias hechas: emús de 1932 (`r02`). Kivoo y Vera: `p08` (la luz) y `p09` (la cita: flotan enamorados y al final ven "algo que en el pueblo nadie sabe", una luz verde; era el ojo de una tortuga gigante) y `p10` (la tortuga: el pueblo está encima; se despierta por un salto y pregunta adónde ir). La siguiente de ficción (2027-01-01, 19:23): la cuarta, con el sitio que más pidan en los comentarios, o el cartero que recibe una carta suya con fecha de mañana, salvo que el usuario elija otra.

## Cola de YouTube (canal kivoo215, 1 subida al día con el plan gratis)
Subido: `curiosidades_02_el_mar.mp4` (2026-12-27, id WNtt3kDvNsA), `pueblo_06_el_crush.mp4` (2026-12-28, id 2sk9Tj-I6J8), `pueblo_07_la_cita.mp4` (2026-12-29, id 6T6Fu6WFz1E).
2. `pueblo_08_la_tortuga.mp4` (2026-12-30, seguido de la cita). Título: "En mi pueblo está PROHIBIDO saltar 🚫 #shorts". Poner "Historia de ficción" en la descripción.
3. `curiosidades_03_el_ascensor.mp4` (2026-12-31). Título: "Se para el ascensor y abrir las puertas es un ERROR 🛗 #shorts"
4. `curiosidades_05_los_dedos.mp4` (2027-01-01). Título: "Tu cuerpo te arruga los dedos A PROPÓSITO 🖐️💧 #shorts"
5. `curiosidades_04_la_sarten.mp4` (2027-01-02). Título: "Tu cuñado está a punto de quemarte la cocina 🔥 #shorts"
6. `curiosidades_06_la_tormenta.mp4` (2027-01-03). Título: "Este árbol es una TRAMPA ⛈️ #shorts"
(Tras publicarlos en TikTok, añadir el perro y los emús.)
Después, los que vayan saliendo en TikTok, en orden. Nunca `video_01_tierra_frena`.

## Instagram (lo pidió el 2026-12-27)
Todavía no está conectado. Cuando el usuario escriba "Instagram", estará abierto: comprobarlo con get_connectors y subir allí lo mismo que en TikTok.
