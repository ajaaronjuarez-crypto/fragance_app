import { describe, expect, it } from 'vitest';

import { appVersion } from './version';

// T-I0-03 · FND-APP-07
describe('appVersion', () => {
  it('returns the short SHA for a commit hash', () => {
    expect(appVersion('0123456789abcdef0123456789abcdef01234567')).toBe('0123456');
  });

  it('falls back to "dev" for anything that is not a hex SHA', () => {
    expect(appVersion('dev')).toBe('dev');
    expect(appVersion('<script>')).toBe('dev');
    expect(appVersion('')).toBe('dev');
  });
});
