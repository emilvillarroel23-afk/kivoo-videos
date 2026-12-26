# Reglas del canal

- **Curiosidades de todo tipo** (animales, espacio, historia, comida, cuerpo…). "La nevera" (`h01`) no gustó: no repetir ese estilo. Los videos de antes (Luna, "En mi pueblo…", ladrón) no se publican.
- **Formato de moda, con estilo propio.** Mirar qué funciona ahora y adaptar el formato, nunca copiar un video ajeno. Primero: "¿Verdad o mentira?" con cuenta atrás (`c01`). Ir variando.
- **Formato que le gusta (referencia que mandó):** situación de peligro en segunda persona ("te pasa a ti"), algo que se agota en pantalla, un "experto" que lo hace mal, pasos claros y útiles, y un final que se une con el principio. Historia, guion y dibujos siempre propios. Ejemplo: `c02` (batería de fuerza, experto del flotador de pato).
- En consejos de seguridad, solo lo que digan fuentes oficiales.
- **Historias interesantes, reales o de ficción** (lo pidió el 2026-12-26). Reales: hechos comprobados con al menos dos fuentes fiables, poner "HISTORIA REAL" en pantalla, sin inventar detalles ni frases, y sin burlarse de víctimas ni meterse con particulares. Ficción: poner "FICCIÓN" en pantalla y en la descripción, idea propia, nunca presentarla como verdad. Siempre: gancho en la primera frase, algo que se complica, giro y final redondo. Kivoo la cuenta y se mete en ella.
- **Horario por tipos:** a las 14:23 un peligro (`c02`-`c04`); a las 19:23, un día historia y al siguiente curiosidad. Las curiosidades son del tipo "lo que creías es mentira" (`c05`): desmentir algo en la primera frase, una sola idea explicada por dentro, comparaciones fáciles y un final que enlaza con el principio para que se repita. Comparar cuál funciona mejor. Si hay varios en cola, publicar solo uno por vez, el de esa hora.
- **Estilo de animación para los videos nuevos (lo pidió el 2026-12-26 con una referencia; copiar solo el estilo, nada más):** ilustración semirrealista en `ilus.js`, ejemplo `r02`. Sin bordes negros, luces y sombras suaves, plumas y pelo a trazos, fondos desenfocados, primerísimos planos con reflejos, sombras largas, cámara que se acerca despacio y subtítulos en etiqueta blanca, con lo importante en rojo. Kivoo es `kiv()` y no debe quedar tapado por la etiqueta. Hoja de prueba: `./ver.sh DIR`. Exportar con `-crf 26 -maxrate 7M -bufsize 14M`.
- **Tu cuñado en lugar del experto del flotador (lo pidió el 2026-12-26):** en los videos nuevos, el listillo que se equivoca es `cunado()`, con el rótulo "TU CUÑADO". No volver a usar al del flotador.
- **Voz nueva por elegir:** mandadas 5 versiones de los emús (`voces.json`): 1 hombre de narrador, 2 mujer, 3 hombre de España, 4 mujer argentina, 5 hombre mexicano. Mientras no elija, usar la 1. Atribución de los datos: voz 3 Sharvard (CC BY 3.0), voz 4 OpenSLR 61 (CC BY-SA 4.0).
- **Kivoo** presenta: sale siempre y lo dice todo, moviendo la boca. Subtítulos grandes siempre.
- Voz grave: `voz.json` con `{"modelo":"voz_grave","tono":0.94,"vel":1.2}`. Comprobarla transcribiéndola.
- Gancho desde el primer fotograma, 22-32 s, y una última pregunta sin responder para que comenten.
- Comprobar cada dato con una búsqueda y redactarlo con exactitud.
- No le gusta: la abuela en Marte, la vaca DJ, los chistes de pompis.
- **Publicar directo, sin pedir permiso** (lo pidió el 2026-12-26), solo en la cuenta kivoo y después de pasar todas las comprobaciones. Dejar cada video en el chat, sin avisos al teléfono.

**Datos ya usados:** pulpo y sus tres corazones; Muralla China desde la Luna (mentira); plátano baya y fresa no; Cleopatra y la Gran Pirámide; Venus gira más lento que rodea el Sol (sin responder en el video: es verdad, 243 días frente a 225). Corriente de resaca (`c02`).

**Publicados:** `curiosidades_02_el_mar.mp4` y `curiosidades_03_el_ascensor.mp4` (2026-12-26). Le encantó: seguir este formato. No publicar `c01` (¿Verdad o mentira?): nunca lo aprobó.

**En cola (si hay uno aquí, la tarea publica este en vez de hacer otro, y luego lo pasa a Publicados):**
- `curiosidades_04_la_sarten.mp4` (`c04`), revisado, para el 2026-12-27 a las 14:23 de España. Descripción: "Tu sartén arde y echarle agua es un ERROR 🔥 ¿Qué harías tú? 👇 #curiosidades #sabiasque #cocina #consejos #kivoo"
- `curiosidades_05_los_dedos.mp4` (`c05`), revisado, para el 2026-12-27 a las 19:23 de España. Descripción: "Tus dedos NO se arrugan porque se llenen de agua 🖐️💧 ¿Lo sabías? 👇 #curiosidades #sabiasque #cuerpohumano #datoscuriosos #kivoo"
- `historia_02_los_emus.mp4` (`r02`), revisado, para el 2026-12-28 a las 19:23 de España. Descripción: "Historia real: Australia mandó soldados contra unos pájaros… y ganaron los pájaros 🪶 ¿Tú habrías ganado? 👇 #historiareal #curiosidades #historia #animales #kivoo" De momento lleva la voz 1; si el usuario elige otra de `voces.json`, cambiarla antes de publicar.

Funciones de dibujo comunes en `estudio/extra.js` (experto del pato, barra que se agota, equis, confeti).

Horario: 14:23 y 19:23 de España.

Siguiente peligro: tormenta en el campo.
Historias hechas: emús de 1932 (`r02`). La siguiente (2026-12-30, 19:23), de ficción: el cartero que recibe una carta suya con fecha de mañana, salvo que el usuario elija otra.
