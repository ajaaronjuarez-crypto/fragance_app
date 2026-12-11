/**
 * T-I0-10 early iPhone spike (S-I0-1). TEMPORARY: removed in T-I0-21.
 *
 * Client-side only checks of the capabilities that could invalidate the PWA plan:
 * passkeys in the installed PWA, IndexedDB persistence, persistent storage and offline start.
 * The passkey is never sent to a server; the challenge is random and unverified on purpose.
 */
import { createStore, get, set } from 'idb-keyval';

const store = createStore('fragrance-spike', 'kv');
const KEY_FIRST_WRITE = 'first_write_at';
const KEY_USER_ID = 'webauthn_user_id';
const KEY_CREDENTIAL_ID = 'webauthn_credential_id';

export type Outcome = { ok: boolean; detail: string; at: string };

export function base64url(bytes: ArrayBuffer | Uint8Array): string {
  const view = bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes);
  let binary = '';
  for (const b of view) binary += String.fromCharCode(b);
  return btoa(binary).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

export function daysBetween(fromIso: string, to: Date): number {
  const ms = to.getTime() - new Date(fromIso).getTime();
  return Math.floor((ms / 86_400_000) * 10) / 10;
}

function now(): string {
  return new Date().toISOString();
}

function randomBytes(n: number): Uint8Array<ArrayBuffer> {
  return crypto.getRandomValues(new Uint8Array(new ArrayBuffer(n)));
}

function errorDetail(err: unknown): string {
  return err instanceof Error ? `${err.name}: ${err.message}` : String(err);
}

export function environment(): Record<string, string | boolean> {
  const nav = navigator as Navigator & { standalone?: boolean };
  return {
    standalone:
      window.matchMedia('(display-mode: standalone)').matches || nav.standalone === true,
    userAgent: navigator.userAgent,
    online: navigator.onLine,
    serviceWorkerControlled: navigator.serviceWorker?.controller != null,
    webauthn: typeof window.PublicKeyCredential === 'function',
    origin: location.origin,
  };
}

/** IndexedDB persistence (AC-APP-05): the first write is kept; later visits report its age. */
export async function indexedDbCheck(): Promise<Outcome> {
  try {
    let first = await get<string>(KEY_FIRST_WRITE, store);
    if (!first) {
      first = now();
      await set(KEY_FIRST_WRITE, first, store);
      return { ok: true, detail: `Dato de prueba guardado por primera vez: ${first}`, at: now() };
    }
    return {
      ok: true,
      detail: `Dato de prueba presente desde ${first} (${daysBetween(first, new Date())} días)`,
      at: now(),
    };
  } catch (err) {
    return { ok: false, detail: errorDetail(err), at: now() };
  }
}

export async function persistCheck(): Promise<Outcome> {
  if (!navigator.storage?.persist) {
    return { ok: false, detail: 'navigator.storage.persist no disponible', at: now() };
  }
  try {
    const granted = await navigator.storage.persist();
    const persisted = await navigator.storage.persisted();
    const est = await navigator.storage.estimate();
    const quotaMb = est.quota ? Math.round(est.quota / 1_048_576) : 0;
    return {
      ok: persisted,
      detail: `persist()=${granted}, persisted()=${persisted}, cuota≈${quotaMb} MB`,
      at: now(),
    };
  } catch (err) {
    return { ok: false, detail: errorDetail(err), at: now() };
  }
}

async function userId(): Promise<Uint8Array<ArrayBuffer>> {
  const stored = await get<string>(KEY_USER_ID, store);
  if (stored) {
    const bin = atob(stored.replace(/-/g, '+').replace(/_/g, '/'));
    return Uint8Array.from(bin, (c) => c.charCodeAt(0));
  }
  const fresh = randomBytes(16);
  await set(KEY_USER_ID, base64url(fresh), store);
  return fresh;
}

/** Creates a discoverable passkey with Face ID (same user id on retries, so it replaces itself). */
export async function createPasskey(): Promise<Outcome> {
  try {
    const credential = (await navigator.credentials.create({
      publicKey: {
        rp: { name: 'Fragrance spike', id: location.hostname },
        user: { id: await userId(), name: 'spike', displayName: 'Fragrance spike' },
        challenge: randomBytes(32),
        pubKeyCredParams: [
          { type: 'public-key', alg: -7 },
          { type: 'public-key', alg: -257 },
        ],
        authenticatorSelection: { residentKey: 'required', userVerification: 'required' },
        attestation: 'none',
        timeout: 120_000,
      },
    })) as PublicKeyCredential | null;
    if (!credential) return { ok: false, detail: 'Sin credencial (cancelado)', at: now() };
    await set(KEY_CREDENTIAL_ID, credential.id, store);
    return {
      ok: true,
      detail: `Passkey creada (${credential.authenticatorAttachment ?? 'sin attachment'})`,
      at: now(),
    };
  } catch (err) {
    return { ok: false, detail: errorDetail(err), at: now() };
  }
}

/** Uses the passkey without naming it (discoverable credential, as the real login will). */
export async function usePasskey(): Promise<Outcome> {
  try {
    const credential = (await navigator.credentials.get({
      publicKey: {
        challenge: randomBytes(32),
        rpId: location.hostname,
        userVerification: 'required',
        allowCredentials: [],
        timeout: 120_000,
      },
    })) as PublicKeyCredential | null;
    if (!credential) return { ok: false, detail: 'Sin credencial (cancelado)', at: now() };
    const expected = await get<string>(KEY_CREDENTIAL_ID, store);
    const response = credential.response as AuthenticatorAssertionResponse;
    const uvFlag = (new Uint8Array(response.authenticatorData)[32] ?? 0) & 0x04;
    return {
      ok: true,
      detail:
        `Acceso con passkey OK; coincide con la creada: ${expected === credential.id}; ` +
        `verificación de usuario (Face ID): ${uvFlag !== 0}`,
      at: now(),
    };
  } catch (err) {
    return { ok: false, detail: errorDetail(err), at: now() };
  }
}

/** Server round trip; after 15+ idle minutes it includes the Cloud Run cold start (plan.md §10). */
export async function latencyCheck(): Promise<Outcome> {
  const start = performance.now();
  try {
    const res = await fetch('/healthz', { cache: 'no-store' });
    const ms = Math.round(performance.now() - start);
    return { ok: res.ok, detail: `HTTP ${res.status} en ${ms} ms`, at: now() };
  } catch (err) {
    return { ok: false, detail: errorDetail(err), at: now() };
  }
}
