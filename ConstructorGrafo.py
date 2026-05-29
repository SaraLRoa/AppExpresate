from Nodo import Nodo
from Grafo import Grafo


class ConstructorGrafo:
    """Construye el grafo completo de preguntas y habilidades."""

    @staticmethod
    def construir() -> Grafo:
        g = Grafo()

        g.agregar_nodo(Nodo(
            "inicio", "pregunta",
            "¿Qué actividad disfrutas más en tu tiempo libre?",
            consejo="¡Genial! Usaremos tus gustos para encontrar tu camino único hacia la expresión.",
            icono="🌟"
        ))

        g.agregar_nodo(Nodo(
            "leer_miedo", "pregunta",
            "Cuando piensas en leer algo en voz alta frente a otros,\n¿qué sientes?",
            consejo="📚 Leer amplía tu vocabulario y te da más recursos para expresarte.",
            habilidad="Comunicación verbal",
            icono="📚"
        ))

        g.agregar_nodo(Nodo(
            "leer_verguenza", "pregunta",
            "¿Cuándo fue la última vez que alguien se burló de cómo hablas\no de lo que dijiste?",
            consejo="La vergüenza suele venir de experiencias pasadas. ¡Podemos trabajar en eso!",
            icono="😶"
        ))

        g.agregar_nodo(Nodo(
            "leer_practica", "habilidad",
            "Tu camino: Club de lectura en voz alta",
            consejo=(
                "✅ PLAN DE ACCIÓN:\n"
                "1. Lee 10 min al día en voz alta (solo, frente al espejo).\n"
                "2. Grábate leyendo y escúchate sin juzgarte.\n"
                "3. Únete a un grupo de lectura o debate literario.\n"
                "4. Aprende técnicas de dicción y respiración.\n\n"
                "🎯 HABILIDADES QUE DESARROLLARÁS:\n"
                "• Vocabulario rico y preciso\n"
                "• Tono y ritmo al hablar\n"
                "• Confianza en tu voz\n"
                "• Capacidad de síntesis y análisis"
            ),
            habilidad="Oratoria + Vocabulario",
            icono="🎤"
        ))

        g.agregar_nodo(Nodo(
            "pintar_miedo", "pregunta",
            "Cuando muestras tu arte a otras personas,\n¿cómo reaccionas ante los comentarios?",
            consejo="🎨 El arte visual entrena tu ojo para ver el mundo con más detalle y expresarlo.",
            habilidad="Creatividad",
            icono="🎨"
        ))

        g.agregar_nodo(Nodo(
            "pintar_narrativa", "pregunta",
            "¿Alguna vez has explicado oralmente lo que quisiste\nrepresentar en una obra tuya?",
            consejo="Explicar tu arte es exactamente como hablar en público: comunicas lo que sientes.",
            icono="🖼️"
        ))

        g.agregar_nodo(Nodo(
            "pintar_practica", "habilidad",
            "Tu camino: Narrador visual",
            consejo=(
                "✅ PLAN DE ACCIÓN:\n"
                "1. Crea una obra y escribe en 5 líneas lo que transmite.\n"
                "2. Practica explicar esas 5 líneas a alguien de confianza.\n"
                "3. Participa en exhibiciones locales o virtuales.\n"
                "4. Usa tus imágenes mentales para apoyar tus discursos.\n\n"
                "🎯 HABILIDADES QUE DESARROLLARÁS:\n"
                "• Pensamiento visual y metafórico\n"
                "• Narrativa personal auténtica\n"
                "• Manejo de la crítica constructiva\n"
                "• Presentación de ideas con apoyo visual"
            ),
            habilidad="Narrativa + Creatividad",
            icono="🎤"
        ))

        g.agregar_nodo(Nodo(
            "cantar_escenario", "pregunta",
            "¿Has cantado o bailado frente a más de 5 personas?",
            consejo="🎵 La música y el baile son formas de comunicación pura y no verbal.",
            habilidad="Expresión corporal",
            icono="🎵"
        ))

        g.agregar_nodo(Nodo(
            "cantar_nervios", "pregunta",
            "Cuando estás ante un público (aunque sea pequeño),\n¿cómo describes tu estado físico?",
            consejo="Los nervios son energía. La clave está en aprender a canalizarlos a tu favor.",
            icono="😅"
        ))

        g.agregar_nodo(Nodo(
            "cantar_practica", "habilidad",
            "Tu camino: Presencia escénica",
            consejo=(
                "✅ PLAN DE ACCIÓN:\n"
                "1. Practica respiración diafragmática (útil en cantar Y al hablar).\n"
                "2. Aprende técnicas de control del escenario: dónde mirar, cómo moverte.\n"
                "3. Únete a un coro, grupo de teatro musical o clases de baile.\n"
                "4. Graba videos cortos de ti mismo y analiza tu lenguaje corporal.\n\n"
                "🎯 HABILIDADES QUE DESARROLLARÁS:\n"
                "• Control de nervios y adrenalina\n"
                "• Lenguaje corporal seguro\n"
                "• Conexión emocional con la audiencia\n"
                "• Presencia escénica natural"
            ),
            habilidad="Presencia + Lenguaje corporal",
            icono="🎤"
        ))

        g.agregar_nodo(Nodo(
            "deporte_equipo", "pregunta",
            "¿Practicas tu deporte de forma individual o en equipo?",
            consejo="🏃 El deporte enseña disciplina, resiliencia y trabajo en equipo: bases del liderazgo.",
            habilidad="Liderazgo",
            icono="🏃"
        ))

        g.agregar_nodo(Nodo(
            "deporte_liderazgo", "pregunta",
            "En situaciones de presión (un partido importante, una competencia),\n¿cómo reaccionas?",
            consejo="La presión en el deporte es similar a la presión de hablar en público. ¡Ya tienes experiencia!",
            icono="🏆"
        ))

        g.agregar_nodo(Nodo(
            "deporte_practica", "habilidad",
            "Tu camino: Liderazgo y comunicación bajo presión",
            consejo=(
                "✅ PLAN DE ACCIÓN:\n"
                "1. Ofrécete como capitán o vocero de tu equipo/grupo.\n"
                "2. Practica dar instrucciones claras durante los entrenamientos.\n"
                "3. Toma un curso de liderazgo deportivo o coaching.\n"
                "4. Aprende a motivar con palabras: pregunta cómo los mejores atletas se comunican.\n\n"
                "🎯 HABILIDADES QUE DESARROLLARÁS:\n"
                "• Comunicación asertiva bajo estrés\n"
                "• Liderazgo natural y motivación\n"
                "• Gestión de emociones en tiempo real\n"
                "• Trabajo en equipo y escucha activa"
            ),
            habilidad="Liderazgo + Asertividad",
            icono="🎤"
        ))

        g.agregar_nodo(Nodo(
            "juegos_tipo", "pregunta",
            "¿Qué tipo de videojuegos prefieres?",
            consejo="🎮 Los videojuegos desarrollan pensamiento estratégico, trabajo en equipo y comunicación digital.",
            habilidad="Estrategia",
            icono="🎮"
        ))

        g.agregar_nodo(Nodo(
            "juegos_online", "pregunta",
            "Cuando juegas en línea con otros,\n¿usas micrófono o chat de voz para comunicarte?",
            consejo="¡Coordinar con compañeros en un juego es hablar en público en versión gamer!",
            icono="🎙️"
        ))

        g.agregar_nodo(Nodo(
            "juegos_practica", "habilidad",
            "Tu camino: Comunicador estratégico",
            consejo=(
                "✅ PLAN DE ACCIÓN:\n"
                "1. Empieza un canal de YouTube o Twitch: explica partidas en voz alta.\n"
                "2. Participa en foros o grupos donde expliques estrategias (escrito → oral).\n"
                "3. Organiza torneos locales y practica anunciar o narrar en vivo.\n"
                "4. Usa los juegos de rol (RPG) para practicar improvisación y narrativa.\n\n"
                "🎯 HABILIDADES QUE DESARROLLARÁS:\n"
                "• Comunicación clara y rápida bajo presión\n"
                "• Pensamiento estructurado al explicar ideas\n"
                "• Colaboración y liderazgo virtual\n"
                "• Improvisación y adaptabilidad"
            ),
            habilidad="Estrategia + Improvisación",
            icono="🎤"
        ))

        g.agregar_nodo(Nodo(
            "final", "final",
            "¡Tu ruta personalizada está lista!",
            consejo=(
                "🚀 RECUERDA SIEMPRE:\n\n"
                "• Hablar en público es una habilidad, no un talento.\n"
                "• Todos los grandes oradores comenzaron con miedo.\n"
                "• La práctica constante supera al perfeccionismo.\n"
                "• Tu historia y tu voz son únicos: el mundo necesita escucharte.\n\n"
                "📌 PRÓXIMOS PASOS GENERALES:\n"
                "1. Practica 5 minutos al día frente al espejo.\n"
                "2. Busca grupos de Toastmasters en tu ciudad.\n"
                "3. Celebra cada pequeño avance.\n\n"
                "¡Tú puedes lograrlo! 🌟"
            ),
            icono="🏅"
        ))

        g.conectar("inicio", "📚 Leer / Escribir", "leer_miedo")
        g.conectar("inicio", "🎨 Pintar / Arte visual", "pintar_miedo")
        g.conectar("inicio", "🎵 Cantar / Bailar", "cantar_escenario")
        g.conectar("inicio", "🏃 Hacer deporte", "deporte_equipo")
        g.conectar("inicio", "🎮 Videojuegos", "juegos_tipo")

        g.conectar("leer_miedo", "😰 Mucho nerviosismo / pavor", "leer_verguenza")
        g.conectar("leer_miedo", "😐 Algo de inseguridad", "leer_verguenza")
        g.conectar("leer_miedo", "😊 Tranquilidad / no me molesta", "leer_practica")
        g.conectar("leer_verguenza", "Sí, hace poco", "leer_practica")
        g.conectar("leer_verguenza", "Fue hace mucho tiempo", "leer_practica")
        g.conectar("leer_verguenza", "Nunca, pero igual siento miedo", "leer_practica")

        g.conectar("pintar_miedo", "😣 Me paralizo ante la crítica", "pintar_narrativa")
        g.conectar("pintar_miedo", "😅 Me pongo nervioso/a pero lo acepto", "pintar_narrativa")
        g.conectar("pintar_miedo", "😎 Lo tomo con calma", "pintar_practica")
        g.conectar("pintar_narrativa", "Sí, lo he hecho", "pintar_practica")
        g.conectar("pintar_narrativa", "No, nunca lo he intentado", "pintar_practica")

        g.conectar("cantar_escenario", "Sí, varias veces", "cantar_nervios")
        g.conectar("cantar_escenario", "Una o dos veces, con mucho nervio", "cantar_nervios")
        g.conectar("cantar_escenario", "No, nunca me he atrevido", "cantar_nervios")
        g.conectar("cantar_nervios", "😓 Temblor, sudoración, mente en blanco", "cantar_practica")
        g.conectar("cantar_nervios", "😬 Mucho nervio pero puedo manejarlo", "cantar_practica")
        g.conectar("cantar_nervios", "😄 Energía y emoción positiva", "cantar_practica")

        g.conectar("deporte_equipo", "Individual (natación, atletismo…)", "deporte_liderazgo")
        g.conectar("deporte_equipo", "Equipo (fútbol, baloncesto…)", "deporte_liderazgo")
        g.conectar("deporte_equipo", "Ambos según el momento", "deporte_liderazgo")
        g.conectar("deporte_liderazgo", "😰 Me bloqueo y me callo", "deporte_practica")
        g.conectar("deporte_liderazgo", "😤 Me enojo o me frustro", "deporte_practica")
        g.conectar("deporte_liderazgo", "💪 Enfoco y dirijo al equipo", "deporte_practica")

        g.conectar("juegos_tipo", "🗺️ Estrategia / RPG", "juegos_online")
        g.conectar("juegos_tipo", "🔫 Acción / shooter", "juegos_online")
        g.conectar("juegos_tipo", "⚽ Deportes / carreras", "juegos_online")
        g.conectar("juegos_tipo", "🧩 Puzzle / aventura individual", "juegos_online")
        g.conectar("juegos_online", "Sí, siempre que puedo", "juegos_practica")
        g.conectar("juegos_online", "A veces, con personas de confianza", "juegos_practica")
        g.conectar("juegos_online", "No, prefiero el chat de texto", "juegos_practica")

        for nid in ["leer_practica", "pintar_practica", "cantar_practica",
                    "deporte_practica", "juegos_practica"]:
            g.conectar(nid, "¡Seguir adelante! →", "final")

        return g