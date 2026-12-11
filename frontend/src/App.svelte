<script lang="ts">
  import Spike from './spike/Spike.svelte';
  import { appVersion } from './version';

  const version = appVersion();
  // T-I0-10: temporary spike screen, removed in T-I0-21.
  let showSpike = $state(false);
</script>

<main>
  <h1>Personal Fragrance Advisor</h1>
  <p class="muted">Esqueleto de I0 Fundaciones. El inicio de sesión llega en la fase B.</p>
  <button type="button" class="link" onclick={() => (showSpike = !showSpike)}>
    {showSpike ? 'Ocultar' : 'Mostrar'} spike iOS (temporal)
  </button>
  {#if showSpike}
    <Spike />
  {/if}
  <footer>Versión {version}</footer>
</main>

<style>
  main {
    max-width: 32rem;
    margin: 0 auto;
    padding: max(2rem, env(safe-area-inset-top)) 1.5rem 2rem;
  }

  h1 {
    font-size: 1.5rem;
    margin: 0 0 0.5rem;
  }

  .muted {
    color: var(--muted);
  }

  .link {
    font: inherit;
    background: none;
    border: none;
    padding: 0;
    color: var(--muted);
    text-decoration: underline;
  }

  footer {
    margin-top: 3rem;
    font-size: 0.85rem;
    color: var(--muted);
  }
</style>
