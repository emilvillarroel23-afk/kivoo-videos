# Reglas del canal

- **Curiosidades de todo tipo** (animales, espacio, historia, comida, cuerpo…). "La nevera" (`h01`) no gustó: no repetir ese estilo. Los videos de antes (Luna, el interruptor de "En mi pueblo…", el ladrón) no se publican.
- **Formato de moda, con estilo propio.** Mirar qué funciona ahora y adaptar el formato, nunca copiar un video ajeno. Primero: "¿Verdad o mentira?" con cuenta atrás (`c01`). Ir variando.
- **Formato que le gusta (referencia que mandó):** situación de peligro en segunda persona ("te pasa a ti"), algo que se agota en pantalla, un "experto" que lo hace mal, pasos claros y útiles, y un final que se une con el principio. Historia, guion y dibujos siempre propios. Ejemplo: `c02` (batería de fuerza, experto del flotador de pato).
- En consejos de seguridad, solo lo que digan fuentes oficiales.
- **Historias interesantes, reales o de ficción** (lo pidió el 2026-12-26). Reales: hechos comprobados con al menos dos fuentes fiables, poner "HISTORIA REAL" en pantalla, sin inventar detalles ni frases, y sin burlarse de víctimas ni meterse con particulares. Ficción: poner "FICCIÓN" en pantalla y en la descripción, idea propia, nunca presentarla como verdad. Siempre: gancho en la primera frase, algo que se complica, giro y final redondo. Kivoo la cuenta y se mete en ella.
- **Horario por tipos:** a las 14:23 un peligro (`c02`-`c04`); a las 19:23, un día historia y al siguiente curiosidad. Las curiosidades son del tipo "lo que creías es mentira" (`c05`): desmentir algo en la primera frase, una sola idea explicada por dentro, comparaciones fáciles y un final que enlaza con el principio para que se repita. Comparar cuál funciona mejor. Si hay varios en cola, publicar solo uno por vez, el de esa hora.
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

**Publicados:** `curiosidades_02_el_mar.mp4` y `curiosidades_03_el_ascensor.mp4` (2026-12-26). Le encantó: seguir este formato. No publicar `c01` (¿Verdad o mentira?): nunca lo aprobó.

**En cola (si hay uno aquí, la tarea publica este en vez de hacer otro, y luego lo pasa a Publicados):**
- `curiosidades_04_la_sarten.mp4` (`s04`, animación nueva), revisado, para el 2026-12-27 a las 14:23 de España. Descripción: "Tu cuñado está a punto de quemarte la cocina 🔥 ¿Tú harías lo mismo? 👇 #curiosidades #sabiasque #cocina #consejos #kivoo"
- `curiosidades_05_los_dedos.mp4` (`s05`, animación nueva), revisado, para el 2026-12-27 a las 19:23 de España. Descripción: "Tu cuerpo te arruga los dedos A PROPÓSITO 🖐️💧 ¿Sabes para qué? 👇 #curiosidades #sabiasque #cuerpohumano #datoscuriosos #kivoo"
- `pueblo_05_la_luz.mp4` (`p06`), revisado, para el 2026-12-28 a las 14:23 de España. Descripción: "En mi pueblo, cuando alguien piensa en ti, se te enciende una luz 💡 ¿Quién enciende la tuya? Díselo 👇 (ficción) #enestepueblo #enmipueblo #historias #animacion #kivoo"
- `historia_02_los_emus.mp4` (`r02`), revisado, para el 2026-12-28 a las 19:23 de España. Descripción: "Historia real: soldados con ametralladoras contra unos pájaros 🪶 ¿Quién crees que ganó? 👇 #historiareal #curiosidades #historia #animales #kivoo" Voz 1, la elegida.

Con la animación nueva: `cocina.js` (cocina, fuego, humo, medidor, pasos) y `bano.js` (mano, agua, baño, bañera). Con la antigua: funciones de dibujo comunes en `estudio/extra.js` (experto del pato, barra que se agota, equis, confeti).

Horario: 14:23 y 19:23 de España.

Siguiente peligro: tormenta en el campo.
Historias hechas: emús de 1932 (`r02`). La siguiente (2026-12-30, 19:23), de ficción: el cartero que recibe una carta suya con fecha de mañana, salvo que el usuario elija otra.
