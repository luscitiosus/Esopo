# Esopo

Aplicación para aprender a leer, entender y memorizar el vocabulario de las fábulas de Esopo en griego antiguo, pensada para Bachillerato.

- 30 fábulas con texto, glosa al tocar, traducción, nota de gramática y preguntas.
- Lectura a fondo de cada una: frase por frase en miembros con traducción literal, formas verbales señaladas, explicación, análisis, comentario y preguntas en griego.
- 684 palabras con enunciado, significado y derivados castellanos. Las 100 más frecuentes cubren el 58 % de las 522 fábulas; las 300 primeras, el 71 %.
- Alfabeto y lectura en voz alta, repaso espaciado y lista imprimible.

## Publicar

En GitHub: *Settings → Pages → Deploy from a branch → `main` / `docs`*. También se puede abrir `docs/index.html` directamente, sin conexión.

## Modificar

Las glosas están en `build/glosas.txt` (número de lema | enunciado | significado | derivados) las traducciones y preguntas en `build/fabulas.py` y la lectura a fondo en `build/lectura.txt`. Después: `python3 build/build.py`.

`build/align.py` regenera `aligned.json`; necesita, en la carpeta desde la que se ejecuta, copias de [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek) y [GLAUx](https://github.com/alekkeersmaekers/glaux).

## Fuentes y licencias

- Texto: K. Halm, *Fabulae Aesopicae collectae*, Leipzig, Teubner, 1872 (dominio público). Digitalización: First1KGreek, CC BY-SA 4.0.
- Lemas y análisis: GLAUx (Alek Keersmaekers; Pedalion Trees), CC BY-SA 4.0. Los datos derivados se comparten con la misma licencia.
- Tipografía: GFS Porson, Greek Font Society, SIL OFL 1.1.
- Programa: Hadrianus Muratellensis me fecit · CC BY-NC-SA 4.0.
