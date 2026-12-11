<script lang="ts">
  // T-I0-10 · TEMPORARY spike screen (S-I0-1). Removed in T-I0-21.
  import { onMount } from 'svelte';

  import { appVersion } from '../version';
  import {
    createPasskey,
    environment,
    indexedDbCheck,
    latencyCheck,
    persistCheck,
    usePasskey,
    type Outcome,
  } from './spike';

  let env = $state<Record<string, string | boolean>>({});
  let results = $state<Record<string, Outcome>>({});
  let copied = $state(false);

  async function run(name: string, check: () => Promise<Outcome>): Promise<void> {
    results[name] = await check();
  }

  onMount(async () => {
    env = environment();
    await run('indexeddb', indexedDbCheck);
    await run('persist', persistCheck);
  });

  async function copy(): Promise<void> {
    const report = { version: appVersion(), env, results, copied_at: new Date().toISOString() };
    await navigator.clipboard.writeText(JSON.stringify(report, null, 2));
    copied = true;
  }
</script>

<section>
  <h2>Spike iOS (temporal)</h2>
  <p class="muted">Pruebas de T-I0-10. Sigue los pasos de <code>spike-pwa-ios.md</code>.</p>

  <ul class="env">
    <li>Modo app (standalone): <strong>{env['standalone'] ? 'sí' : 'no'}</strong></li>
    <li>Con conexión: <strong>{env['online'] ? 'sí' : 'no'}</strong></li>
    <li>Service worker activo: <strong>{env['serviceWorkerControlled'] ? 'sí' : 'no'}</strong></li>
    <li>WebAuthn disponible: <strong>{env['webauthn'] ? 'sí' : 'no'}</strong></li>
  </ul>

  <div class="buttons">
    <button type="button" onclick={() => run('passkey_create', createPasskey)}>1. Crear passkey</button>
    <button type="button" onclick={() => run('passkey_get', usePasskey)}>2. Entrar con passkey</button>
    <button type="button" onclick={() => run('persist', persistCheck)}>3. Pedir almacenamiento persistente</button>
    <button type="button" onclick={() => run('latency', latencyCheck)}>4. Medir latencia del servidor</button>
    <button type="button" onclick={copy}>{copied ? 'Copiado ✓' : 'Copiar resultados'}</button>
  </div>

  <dl>
    {#each Object.entries(results) as [name, r] (name)}
      <dt class={r.ok ? 'ok' : 'fail'}>{r.ok ? '✓' : '✗'} {name}</dt>
      <dd>{r.detail}</dd>
    {/each}
  </dl>
</section>

<style>
  section {
    margin-top: 2rem;
    padding-top: 1rem;
    border-top: 1px solid var(--muted);
  }

  h2 {
    font-size: 1.1rem;
  }

  .muted {
    color: var(--muted);
  }

  .env {
    padding-left: 1.2rem;
  }

  .buttons {
    display: grid;
    gap: 0.6rem;
    margin: 1rem 0;
  }

  button {
    font: inherit;
    padding: 0.8rem;
    border-radius: 0.6rem;
    border: 1px solid var(--muted);
    background: transparent;
    color: var(--fg);
  }

  dt.ok {
    color: #7bd88f;
  }

  dt.fail {
    color: #ff8a80;
  }

  dd {
    margin: 0 0 0.8rem;
    word-break: break-word;
  }
</style>
