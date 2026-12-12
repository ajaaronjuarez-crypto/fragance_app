# Spike: la PWA en el iPhone (S-I0-1)

| Campo | Valor |
|---|---|
| Estado | **En curso**: fase temprana (T-I0-10); se completa en T-I0-22 (push) y T-I0-24 (informe) |
| Requerimientos | FND-APP-01, 04, 05, 06; FND-DOC-06 |
| Criterios | AC-APP-01, AC-APP-04, AC-APP-05 (y AC-APP-06 en T-I0-22) |
| Punto de corte | **Si las passkeys fallan en la PWA instalada, se detiene la fase B y se reabre DP-5** (`tasks.md`, T-I0-10) |

> La pantalla del spike es temporal (botón "Mostrar spike iOS" en la app) y se retira en T-I0-21. La passkey que se crea es desechable: vive en el dominio `run.app` provisional y nunca se envía al servidor.

## 1. Datos de la prueba

| Campo | Valor |
|---|---|
| Dispositivo | iPhone 16 Pro Max |
| Versión de iOS | _(Ajustes → General → Información)_ |
| URL probada | _(https://...run.app)_ |
| Versión de la app | _(pie de la pantalla)_ |
| Fecha de inicio | _(AAAA-MM-DD)_ |

## 2. Pasos en el iPhone (≈ 30 minutos)

1. **Instalar (AC-APP-01).** Abre la URL en **Safari** → botón **Compartir** → **Agregar a pantalla de inicio** (en iOS reciente puede estar en "Ver más"). Si aparece la opción **Abrir como app web**, déjala activada → **Agregar**.
2. Abre la app **desde el ícono** de la pantalla de inicio. Debe abrir sin barra de Safari. Pulsa **Mostrar spike iOS (temporal)** y anota "Modo app (standalone)".
3. **Passkey (S-I0-1).** Pulsa **1. Crear passkey** → acepta con Face ID. Luego **2. Entrar con passkey** → elige la passkey "Fragrance spike" → Face ID. Repite el paso 2 tres veces, cerrando la app por completo entre intentos (desliza hacia arriba en el selector de apps), porque los reportes de fallas son intermitentes.
4. **Almacenamiento persistente (AC-APP-05).** Pulsa **3. Pedir almacenamiento persistente** y anota el resultado. La línea `indexeddb` registra la fecha del primer dato guardado: el conteo de 7 días empieza hoy.
5. **Latencia y arranque en frío.** Pulsa **4. Medir latencia del servidor**. Repítelo después de más de 15 minutos sin usar la app: la segunda medición incluye el arranque en frío de Cloud Run.
6. **Sin conexión (AC-APP-04, shell).** Activa el **modo avión**, cierra la app por completo y ábrela desde el ícono. Debe mostrar la pantalla; en el spike, "Con conexión: no". Desactiva el modo avión.
7. Pulsa **Copiar resultados** y pega el texto en el hilo del proyecto.
8. **No abras la app durante 7 días** (no borres datos de Safari). Al octavo día ábrela, muestra el spike y vuelve a copiar los resultados: la línea `indexeddb` debe decir "presente desde ... (≥ 7 días)".

## 3. Resultados

| Capacidad | Criterio | Resultado | Notas |
|---|---|---|---|
| Instalación en pantalla de inicio, sin barra del navegador | AC-APP-01 | _pendiente_ | |
| Crear passkey en la PWA instalada | S-I0-1 | _pendiente_ | |
| Usar la passkey (3 intentos con la app cerrada entre ellos) | S-I0-1 | _pendiente_ | |
| `navigator.storage.persist()` | AC-APP-05 | _pendiente_ | |
| Dato en IndexedDB tras 7 días sin abrir | AC-APP-05 | _pendiente (fecha de fin: ...)_ | |
| Abrir sin conexión (shell) | AC-APP-04 | _pendiente_ | El estado de datos sin conexión se valida en T-I0-18 |
| Latencia en caliente / tras inactividad | Riesgo de `plan.md` §10 | _pendiente_ | |
| Notificación push | AC-APP-06 | _T-I0-22_ | |

Valores posibles: **funciona**, **funciona con limitaciones** (describirlas) o **no funciona**. Un "no funciona" en AC-APP-01, 04 o 05 abre una DP y bloquea I1 (`acceptance.md`).

## 4. Verificación automatizada previa (entorno de Claude, 2026-12-11)

En Chromium sin interfaz, con el autenticador virtual de WebAuthn, contra la imagen de contenedor: crear y usar la passkey funcionó (con verificación de usuario), el dato se guardó en IndexedDB, la app abrió sin red desde el service worker y no hubo violaciones de CSP. `persist()` devolvió `false`, lo esperado en Chromium sin interfaz. **Esto no sustituye la prueba en el iPhone**: Safari y iOS son justo lo que se quiere medir.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Plantilla y pasos del spike temprano (T-I0-10). |
