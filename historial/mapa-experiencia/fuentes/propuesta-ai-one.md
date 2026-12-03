# ai-one — propuesta de estructura y esquema (para visto bueno)

## 1. Estructura del repo `frguzmanvillanueva/ai-one-skill` (público)

```
ai-one-skill/
├─ README.md                 instalación: Claude Code, ZIP en claude.ai, Cowork (es/en)
├─ CHANGELOG.md
├─ LICENSE
├─ .github/workflows/release.yml   por cada tag: arma ai-one-vX.Y.Z.zip (sin evals/)
└─ ai-one/                   ← raíz del ZIP (el nombre debe coincidir con `name`)
   ├─ SKILL.md               corto: qué es, detectar entorno, router de modos
   │                         (instalar · vuelta · revisar permisos · desinstalar), reglas de oro
   ├─ references/
   │  ├─ entornos.md         qué hay en Claude Code / Cowork / claude.ai y cómo detectarlo
   │  ├─ permisos.md         pruebas sin efecto, semáforo, registro, re-chequeo, vencidos, límites
   │  ├─ instalacion.md      primera vez, 8 pasos
   │  ├─ esquema.md          contrato de datos del artefacto (sección 2)
   │  ├─ inbox.md            tarjetas, estados, sospechosas, deshacer
   │  ├─ moc.md              estructura, estancados, personas, copia Markdown/Obsidian
   │  ├─ loop.md             vuelta, candado, marcas, frecuencia, consumo, modo manual
   │  ├─ delegar.md          (v0.3) cola, salida, niveles
   │  └─ operacion.md        respaldo Git, versiones y migración, crecimiento, avisos, desinstalar
   ├─ assets/artefacto/      plantilla(s) HTML que entrega la sesión del prototipo
   ├─ scripts/               opcionales, solo donde hay shell (exportar MoCs a Markdown, etc.)
   └─ evals/                 casos por etapa, primero permisos
```

Instrucciones de la skill en inglés (mejor adherencia y la pueden leer tus compañeros); todo lo que ve el usuario, en su idioma (es/en).
Frontmatter solo con `name`, `description`, `license`, `compatibility`, `metadata` (version): son las únicas que acepta claude.ai.

## 2. Esquema de datos del artefacto (capacidad `db`)

La skill escribe con versión (`if_version`): si el usuario editó algo, se relee y gana el usuario.

| Colección / doc | Qué guarda | Etapa |
|---|---|---|
| `meta/app` | versionEsquema, versionSkill, idioma, zona, dondeCorreLoop, creado, tourVersion (la skill la sube cuando añade algo importante) | 0.1 |
| `data/users/{yo}/ui` | tourVistoVersion: si es menor que `tourVersion`, el tour se vuelve a mostrar; botón "Ver el tour otra vez" en Ajustes | 0.1 |
| `ajustes/general` | exclusiones, historial elegido, aprobaciones, avisos, topes, respaldo, gestor de tareas, pausas, revisión semanal, espejos, regla de carpetas | 0.1 |
| `permisos/{conector-cuenta}` | conector, cuenta, para (1 línea), siNoSeDa, esencial, estado (verde · rojo · vencido · limite-uso · no-se-usa), entorno, ultimaPrueba, ultimaLecturaOk, arreglo, enlace, compartido | 0.1 |
| `registroPermisos/{id}` | qué se dio o quitó, cuándo, para qué, entorno (solo se agrega) | 0.1 |
| `tarjetas/{id}` | agrupadaPor (chat · persona · proyecto), titulo, fuentes[], porque, prioridad, estado (nueva · aprobada · parcial · aplicada · descartada · error · revertida · esperando-permiso), sospechosa, motivoDescarte, puntos[{id, accion, texto, destino, estado, permisoRequerido, editadoPorUsuario}] | 0.1 |
| `mocs/{id}` | tipo (área · proyecto), areaId, estatus (activo · en-pausa · esperando · terminado), banderas {estancado, foco, propuesto}, encabezado (siguientePaso, fechaLimite, siguienteHito, actualizado), objetivo / estándar, miCancha[], canchaOtros[{personaId, que, desde}], hitos[], decisiones[{fecha, texto, origen}], personas[], fuentes[], ideas[{texto, estado}] | 0.1 |
| `sinAsignar/{id}` | lo que no encaja todavía | 0.1 |
| `personas/{id}` | nombre, ids {tel[], correos[], slack[]} | 0.1 |
| `historial/{id}` | acción aplicada, desde qué tarjeta, en qué MoC, estadoAnterior (para deshacer), deshacible | 0.1 |
| `marcas/{fuente-cuenta}` | hasta dónde se leyó cada fuente | 0.1 |
| `loop/estado` | estado, candado {desde, entorno, vueltaId}, ultima, proxima, frecuenciaMin, vueltasSinNada | 0.1 (manual) / 0.2 |
| `vueltas/{id}` | inicio, duración, tokens o estimado, % de consumo si existe, nuevos, errores | 0.2 |
| `delegadas/{id}`, `colaSalida/{id}` | cola con prioridad; salida visible, editable y cancelable | 0.3 |
| `reglas/{id}`, `estilo/guia`, `estiloCambios/{id}`, `espejos/{id}`, `metricas/{semana}` | reglas, guía de estilo y su registro, espejos, ¿está sirviendo? | 0.4 |

### Ajustes al esquema tomados de tu skill `dashboard` (aprobados para reusar)

- **Tarjeta = varias propuestas.** Cada punto de `tarjetas/{id}.puntos[]` lleva los campos de tu `propuestas/<id>`: `origen` (skill · usuario), `tipo`, `porque`, `fuentes`, `destino {id, version}` (para detectar que el MoC cambió desde que se propuso), `cambios` (lo concreto a escribir), `importancia` 1–3, `nota`, `decididaEn`, `aplicadaEn`, `reemplazaA`.
- **Estados de punto:** nueva · aprobada · descartada · aplicada · conflicto (final; se re-propone con `reemplazaA`) · vencida · con-error · revertida · esperando-permiso. El estado de la tarjeta se deriva (parcial = algunos aplicados). Más `cola` para lo que excede el tope del inbox.
- **Vencer:** lo informativo sin decidir a los 7 días (opcional); nunca lo de origen usuario ni lo que lleva `reemplazaA`.
- **`loop/estado`** = tu `sistema/registro`: `corriendo`, `inicio`, `tipo`, y `trabadaDesde` si encuentra una vuelta vieja con candado (más de 45 min) → sigue y lo marca en rojo en el artefacto.
- **`marcas/{fuente-cuenta}`** = tu `sistema/marcas`, pero un doc por cuenta (para dos Gmail); solo avanza si esa fuente leyó bien.
- **Idempotencia:** cada cambio aplicado en un MoC deja en su historial el id del punto, para no aplicarlo dos veces.

### Lo que la página pide y la skill hace (del inventario del prototipo)

- `loop/solicitud {pedidaEn, por}`: botón "Pedir vuelta"; la siguiente revisión barata fuerza una vuelta completa.
- `permisos/{id}.reprobar`: "Ya lo arreglé"; la siguiente vuelta prueba ese permiso primero.
- `historial/{id}.deshacerPedido`: deshacer lo espejado fuera (calendario, tareas); lo de la db lo revierte la página.
- `meta/espacio {bytesEstimados, limiteSupuesto, pct, estimado, medidoEn, porColeccion}`: lo estima la skill una vez al día (no hay API de cuota).
- Espejos: la skill los publica privados; **compartirlos lo hace el usuario a mano** (la herramienta no puede cambiar quién ve un artefacto).

### Rastreo de fuentes (aprobado)

- **Fuente = puntero:** `{conector, cuenta, id, enlace, fecha}` (p. ej. `gmail-trabajo`, id del correo, enlace directo si el conector lo da). Se usa en `tarjetas.fuentes[]`, `puntos[].fuentes[]` y `mocs.fuentes[]`.
- **Cadena completa:** `mocs.decisiones[].origen = {tarjetaId, puntoId, fuentes[]}`; `historial/{id}` también lleva `puntoId` y fuentes. Decisión → punto aprobado → mensaje original.
- **`extracto`** de una o dos líneas, solo en decisiones, para que la evidencia sobreviva si se borra el mensaje. Nunca de lo excluido.
- **Al archivar en Git**, fuentes y extractos viajan con la tarjeta; el MoC conserva la decisión, su origen y un `archivo` (enlace al JSON archivado).
- **Copia Markdown/Obsidian:** cada decisión con su fuente (enlace y fecha) y el extracto como cita `>`.
- Consecuencia: el repo de respaldo del usuario (distinto del repo público de la skill) debe ser **privado**; la instalación lo exige o lo advierte.

## 3. Lo que encontré en la documentación (y cambia el diseño)

1. **El loop de 30/15 min no cabe en todas partes.** Rutinas en la nube de Claude Code: mínimo cada hora. Cowork: cada hora como mínimo (horaria, diaria, semanal). Solo las tareas programadas de Claude Code Desktop permiten menos de una hora, y únicamente con la app abierta y la compu despierta. Propuesta: frecuencia adaptable en Claude Code Desktop; en Cowork o la nube, base de 1 h.
2. **No existe "vuelta de prueba dentro de la tarea" documentada.** Alternativa: crear la tarea, lanzar "Ejecutar ahora" y que esa corrida escriba su resultado en `permisos`/`vueltas`; la skill lo revisa antes de dar verde.
3. **Permisos sin nadie presente.** Claude Code: se preconfigura en `.claude/settings.json` (`mcp__servidor__*`), funciona para tareas de Desktop. Cowork: un conector en "preguntar siempre" hace que la tarea espere u omita la herramienta; hay reportes (sin confirmar) de que "permitir siempre" no persiste en tareas programadas → la prueba real es obligatoria. claude.ai: no hay forma documentada de preconfigurar.
4. **Las skills no se sincronizan entre entornos.** Si el loop corre en Cowork o en la nube, la skill tiene que estar subida (ZIP) a la cuenta de claude.ai, aunque la instales en Claude Code.
5. **Detectar el entorno:** solo Claude Code lo dice (`CLAUDECODE=1`). En Cowork y claude.ai, por prueba de herramientas disponibles y, si hay duda, preguntando.
6. **Consumo:** en Claude Code Desktop hay una herramienta (`get_usage`, la que ya usa tu dashboard) que da el % de la ventana de 5 h y de la semana; en la terminal, solo vía la línea de estado (Pro/Max). En Cowork y claude.ai, estimación.

## 4. Cómo corre una vuelta (reusado de tu dashboard)

1. **¿Hay trabajo?** Sin leer manuales: candado de `loop/estado`, consultas baratas a la db (puntos aprobados, cola de salida, delegadas) y una revisión rápida de "¿hay algo nuevo?" por fuente. Si no hay nada, registra la vuelta y termina en pocos pasos.
2. **Hay trabajo:** toma el candado, revisa permisos de lo que va a usar, y lanza un subagente por fuente (o por cuenta) que solo lee y devuelve JSON con hallazgos y su nueva marca. Donde no hay subagentes (claude.ai), lee las fuentes una por una.
3. El agente principal deduplica entre fuentes, arma tarjetas, aplica lo aprobado, avanza marcas solo de las fuentes que leyeron bien, suelta el candado y registra el consumo.
7. **Artefacto con base de datos:** la capacidad `db` existe en tu cuenta, pero no está en la documentación pública; escribirle desde Cowork/claude.ai se verifica en la prueba de permisos de la instalación.
8. **Límites de la descripción:** 1 024 caracteres según la plataforma, 200 según la ayuda de claude.ai → la escribo bajo 200 para no fallar.
