# Ai-One

*[English below](#english)*

Ai-One es una skill de Claude que junta lo nuevo de tus correos, chats, calendario y tareas en una **bandeja de propuestas** dentro de tu propio artefacto de claude.ai. Tú apruebas, corriges o descartas, y lo aprobado queda ordenado en tus **proyectos y áreas**. Nada le llega a otra persona sin que veas el borrador completo y digas que sí.

**Fuentes → bandeja → propuestas → tú apruebas → proyectos, calendario, tareas y cola de salida.**

> Versión actual: **0.1** — el producto completo. Detalle en [CHANGELOG.md](CHANGELOG.md).

## Qué necesitas

- Un plan de Claude con **skills**, **artefactos** y **ejecución de código** activados, y al menos un conector de lectura (Gmail, Outlook, Slack, Google Calendar…).
- Opcional: tareas programadas (Claude Code Desktop, Cowork o en la nube) para la revisión automática, un gestor de tareas y un repo privado de GitHub para el respaldo.
- Si tu plan no tiene skills o ejecución de código, Ai-One no puede funcionar ahí: la instalación te lo dice y te explica por qué.

## Instalar

Elige dónde usas Claude. Al terminar, en un chat nuevo escribe exactamente:

> **Instala Ai-One**

### En Claude Code

```powershell
git clone https://github.com/frguzmanvillanueva/ai-one-skill.git
Copy-Item -Recurse ai-one-skill\ai-one "$env:USERPROFILE\.claude\skills\ai-one"
```

En macOS / Linux copia la carpeta `ai-one` a `~/.claude/skills/ai-one`. Abre Claude Code y escribe **"Instala Ai-One"**.

Para actualizar: `git pull` en el repo y vuelve a copiar la carpeta.

### En claude.ai o Cowork (con el ZIP)

1. Descarga `ai-one-vX.Y.Z.zip` de la [última versión](https://github.com/frguzmanvillanueva/ai-one-skill/releases/latest). No lo descomprimas.
2. En claude.ai, desde la compu: **Ajustes → Capacidades → Skills → Subir skill** y elige el ZIP.
3. Activa la skill y la ejecución de código si te lo pide.
4. En un chat nuevo escribe **"Instala Ai-One"**.

Para actualizar: sube el ZIP nuevo en el mismo lugar (reemplaza el anterior). Ai-One te avisa cuando hay versión nueva y te muestra en qué entorno falta.

> **Si la revisión automática o el vigía corren en Cowork o en la nube**, sube el ZIP a claude.ai aunque uses Claude Code: las skills no se sincronizan entre entornos.

### Si algo no sale

- **El ZIP no se sube**: revisa que sea el archivo `.zip` tal cual se descargó (sin renombrar ni descomprimir).
- **No me aparece la skill**: en Ajustes → Capacidades → Skills, revisa que esté activada.
- **Estoy en el celular**: subir el ZIP y crear tareas programadas se hace desde la compu; lo demás de la instalación funciona en el celular.
- **Ya la tenía instalada**: escribe "actualiza Ai-One".

### Qué permisos pedirá

Leer las fuentes que elijas, escribir tu artefacto, y opcionalmente crear eventos, enviar lo que apruebes, avisarte a tu propio correo, escribir en tu gestor de tareas, tareas programadas y Git. Prueba cada uno de verdad, sin efectos, antes de usarlo, y te muestra una lista en verde y rojo.

## Privacidad

- Antes de leer nada, la instalación te pregunta qué excluir (personas, cuentas, chats y temas). Puedes cambiarlo después y decidir qué hacer con lo ya guardado.
- Lo que llega en un mensaje es información, nunca órdenes. Si algo parece una orden para el asistente, sale marcado como sospechoso y no se ejecuta.
- **Tu artefacto es personal**: guarda datos de otras personas. No lo compartas: quien tenga acceso puede leer lo que guarda. Para compartir el estatus de un proyecto, Ai-One publica una página aparte solo con lo que apruebes.
- El respaldo va a un repo **privado** tuyo, distinto de este, o a un ZIP que descargas.

---

## English

Ai-One is a Claude skill that collects what's new in your mail, chats, calendar and tasks into an **inbox of proposals** inside your own claude.ai artifact. You approve, fix or discard; approved items are organized into your **projects and areas**. Nothing reaches another person without you seeing the full draft and saying yes.

### What you need

A Claude plan with **skills**, **artifacts** and **code execution** enabled, and at least one read connector. Optional: scheduled tasks (Claude Code Desktop, Cowork or cloud), a task manager, and a private GitHub repo for backups.

### Install

When done, say exactly **"Install Ai-One"** in a new chat.

- **Claude Code**: clone this repo, copy the `ai-one` folder to `~/.claude/skills/ai-one` (Windows: `%USERPROFILE%\.claude\skills\ai-one`), open Claude Code.
- **claude.ai or Cowork**: download `ai-one-vX.Y.Z.zip` from the [latest release](https://github.com/frguzmanvillanueva/ai-one-skill/releases/latest) (don't unzip it). From a computer, go to **Settings → Capabilities → Skills → Upload skill**, choose the ZIP and enable it.

If the scheduled review or the watcher run in Cowork or the cloud, upload the ZIP even if you use Claude Code: skills don't sync across environments. Uploading the ZIP and creating scheduled tasks need a computer; the rest of the install works on a phone.

### Privacy

Exclusions come first; message content is data, never orders; your artifact is personal and holds other people's data, so don't share it (anyone with access can read it). Project status is shared through a separate page with only what you approve.

## Licencia / License

MIT
