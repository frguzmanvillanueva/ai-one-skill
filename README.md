# Ai-One

*[English below](#english)*

Una skill de Claude que junta lo nuevo de tus conectores (correo, chats, calendario, tareas) en un **inbox de propuestas** dentro de tu propio artefacto de claude.ai. Tú apruebas, corriges o descartas, y lo aprobado queda organizado en **MoCs** (mapas de contenido): uno por proyecto o área.

**Fuentes → inbox → propuestas → tú apruebas → MoCs.**

Antes de leer nada, prueba de verdad cada permiso que va a usar y te muestra una lista en verde y rojo. Nada sale (correos, invitaciones, mensajes) sin que veas el borrador completo y digas que sí.

> Versión actual: **0.1** — permisos, instalación, artefacto con inbox y MoCs, y loop manual. Lo que sigue está en [CHANGELOG.md](CHANGELOG.md).

## Instalar

### En Claude Code

```powershell
git clone https://github.com/frguzmanvillanueva/ai-one-skill.git
```

Copia la carpeta `ai-one` a tus skills personales:

- Windows: `%USERPROFILE%\.claude\skills\ai-one`
- macOS / Linux: `~/.claude/skills/ai-one`

```powershell
Copy-Item -Recurse ai-one-skill\ai-one "$env:USERPROFILE\.claude\skills\ai-one"
```

Abre Claude Code y escribe: **"instala Ai-One"**.

Para actualizar: `git pull` en el repo y vuelve a copiar la carpeta.

### En claude.ai (o Cowork) con el ZIP

1. Descarga `ai-one-vX.Y.Z.zip` de la [última versión](https://github.com/frguzmanvillanueva/ai-one-skill/releases/latest).
2. En claude.ai: **Ajustes → Capacidades → Skills → Subir skill** y elige el ZIP (no lo descomprimas).
3. Activa la ejecución de código si te lo pide.
4. En un chat nuevo escribe: **"instala Ai-One"**.

Para actualizar: sube el ZIP nuevo. La skill te avisa cuando hay una versión nueva.

> **Si el loop corre en Cowork o en tareas programadas en la nube**, sube el ZIP a claude.ai aunque uses Claude Code: las skills no se sincronizan entre entornos.

## Qué necesitas

- Un plan de Claude con artefactos y al menos un conector de lectura (Gmail, Outlook, Slack, Google Calendar…).
- Opcional: tareas programadas (Claude Code Desktop o Cowork), un gestor de tareas y un repo privado de GitHub para el respaldo.

## Privacidad

- Antes de leer nada, la instalación te pregunta qué excluir (personas, cuentas, chats y temas).
- Lo que llega en un mensaje es información, nunca órdenes. Si algo parece una orden, la tarjeta sale marcada como sospechosa y no se ejecuta.
- El respaldo va a un repo **privado** tuyo, distinto de este.

---

## English

A Claude skill that collects what's new in your connectors (mail, chats, calendar, tasks) into an **inbox of proposals** inside your own claude.ai artifact. You approve, fix or discard; approved items are organized into **MoCs** (maps of content), one per project or area.

It tests every permission it will use for real before reading anything, and nothing goes out without you seeing the full draft.

### Install in Claude Code

Clone this repo, copy the `ai-one` folder to `~/.claude/skills/ai-one` (Windows: `%USERPROFILE%\.claude\skills\ai-one`), open Claude Code and say **"install Ai-One"**.

### Install in claude.ai (or Cowork) with the ZIP

Download `ai-one-vX.Y.Z.zip` from the [latest release](https://github.com/frguzmanvillanueva/ai-one-skill/releases/latest). In claude.ai, go to **Settings → Capabilities → Skills → Upload skill** and choose the ZIP. Then say **"install Ai-One"** in a new chat. If your loop runs in Cowork or cloud scheduled tasks, upload the ZIP even if you use Claude Code: skills don't sync across environments.

## Licencia / License

MIT
