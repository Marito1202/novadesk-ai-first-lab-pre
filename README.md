# NovaDesk — AI-First Software Architecture (starter web/cloud)

**Caso 100% sintético para aprendizaje.** API FastAPI + SQLite y documentación SDD; mismo repositorio para 4 sesiones AI DevOps y 3 de AI QA.

## Importante: herramientas gratuitas web
- GitHub personal Free (repositorio público) + GitHub Issues/Projects + GitHub Actions estándar: sin costo de software dentro de las condiciones del plan.
- GitHub Codespaces desde navegador: requiere cuota gratuita suficiente; elegir máquina de 2 cores. **No requiere VS Code local, Python local, Ollama ni Docker Desktop**.
- Copilot Free puede asistir con código dentro de sus límites; IA de pago, modelos locales y APIs con tarjeta NO son prerrequisitos.
- Se puede compilar contenedores en runner de GitHub Actions más adelante sin Docker Desktop local.
- No usar código, nombres, contraseñas, tokens o información de clientes reales: el repositorio será público.

## Preparar un repositorio desde cero sin instalar software local

1. En https://github.com/new crea un repositorio **público** con nombre `novadesk-ai-first-lab` y README inicial para permitir abrir Codespaces.
2. Abre su página, selecciona **Code → Codespaces → Create codespace on main** (máquina de 2 cores si ofrece la elección).
3. En el VS Code del navegador, arrastra el ZIP `NovaDesk_AI_First_Starter.zip` al panel de archivos (o usa la opción Upload). Si queda en la raíz del workspace, **no** lo descomprimas dentro de una subcarpeta duplicada; el ZIP contiene `app/`, `docs/`, etc. en su raíz.
4. Desde el terminal **del Codespace**, ejecuta:

   ```bash
   unzip -o NovaDesk_AI_First_Starter.zip
   rm NovaDesk_AI_First_Starter.zip
   python -m pip install -r requirements.txt
   python -m pytest -q
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```

   Si el navegador avisa que hay archivos ya existentes, revisa el contenido antes de reemplazarlos.
5. En **Ports**, abre el puerto 8000 (privado). Visita `/docs` y `/health` en la URL reenviada por Codespaces.
6. Para guardar el proyecto en GitHub, detén el servidor (`Ctrl+C`) y ejecuta:

   ```bash
   git add .
   git commit -m "chore: starter NovaDesk listo para laboratorio"
   git push
   ```

7. En el repositorio abre **Actions** y comprueba el workflow `CI-basico`.
8. Abre **Issues** y crea historias HU-01 a HU-05 (manualmente o `bash scripts/setup_issues.sh`). Crea un GitHub Project tipo **Board** para el backlog.
9. Cuando acabes, **detén** el Codespace desde https://github.com/codespaces para preservar cuota de computación.

> Alternativa: si no puedes subir ZIP a Codespaces, descárgalo y extráelo para subir sus archivos por la interfaz web GitHub. No ejecuta herramientas pesadas localmente.

## Primer comando de prueba

```bash
python -m pytest -q
```

**Resultado esperado**: 5 tests passing (puede cambiar según el avance del curso).

## URL para la API
La URL de reenvío de Codespaces cambia y puede estar protegida. Desde la vista Ports elige Open in Browser y añade `/docs`. No usar esa URL como despliegue permanente.

## Objetivo formativo (sesión 01)
Demostrar la cadena:

`SDD → HU → GitHub Issue → rama → commit → Pull Request → CI → tablero`

Ver `docs/session_01_orquestacion.md` para ejercicios y tiempo.

## Contenidos y observaciones de seguridad
- No hay autenticación de usuarios en esta versión. NO desplegar públicamente con datos reales.
- El archivo `data/novadesk.db` no se sube al repo.
- No registrar jamás credenciales en `.env` o comentarios de Issues.
- Algunos servicios gratuitos tienen límites de cuota y elegibilidad. Verifica las condiciones de tu cuenta antes de dictar.
- El workflow `CI-basico` comprueba solo las pruebas iniciales: **no es un release gate de producción**.
- La automatización autónoma del estado de tareas y las funciones MCP se implementarán en la sesión 02, no en este starter.
