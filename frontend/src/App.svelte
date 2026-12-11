<script lang="ts">
  import { appVersion } from './version';

  const version = appVersion();
</script>

<main>
  <h1>Personal Fragrance Advisor</h1>
  <p class="muted">Esqueleto de I0 Fundaciones. El inicio de sesión llega en la fase B.</p>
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

  footer {
    margin-top: 3rem;
    font-size: 0.85rem;
    color: var(--muted);
  }
</style>
