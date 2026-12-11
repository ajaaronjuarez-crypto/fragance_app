/** Short commit SHA of the deployed build, or "dev" locally (FND-APP-07). */
export function appVersion(raw: string = __APP_VERSION__): string {
  const value = raw.trim();
  return /^[0-9a-f]{7,40}$/.test(value) ? value.slice(0, 7) : 'dev';
}
