import { describe, expect, it } from 'vitest';

import { base64url, daysBetween } from './spike';

// T-I0-10 helpers
describe('spike helpers', () => {
  it('encodes base64url without padding', () => {
    expect(base64url(new Uint8Array([251, 255, 191]))).toBe('-_-_');
    expect(base64url(new Uint8Array([1]))).toBe('AQ');
  });

  it('computes elapsed days with one decimal', () => {
    expect(daysBetween('2026-12-01T00:00:00Z', new Date('2026-12-08T12:00:00Z'))).toBe(7.5);
  });
});
