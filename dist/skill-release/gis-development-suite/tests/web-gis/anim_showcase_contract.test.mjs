import assert from 'node:assert/strict';
import test from 'node:test';
import { resolveMotionMode, stepParticles, escapePlainText } from '../../examples/web-development/an-demo-showcase/showcase.mjs';

test('ANIM showcase respects reduced motion and Canvas fallback cleanly', () => {
  const reduced = resolveMotionMode({ prefersReducedMotion: true, canvasSupported: true });
  assert.equal(reduced.animate, false);
  assert.equal(reduced.paused, true);

  const fallback = resolveMotionMode({ prefersReducedMotion: false, canvasSupported: false });
  assert.equal(fallback.renderer, 'svg-fallback');
  assert.equal(fallback.fallbackActive, true);
  assert.equal(fallback.animate, false);

  const pts = [{ x: 10, y: 10, vx: 5, vy: 5 }];
  assert.deepEqual(stepParticles(pts, 100, 100, { animate: false }), pts);
  const moved = stepParticles(pts, 100, 100, { animate: true });
  assert.equal(moved[0].x, 15);
  assert.equal(escapePlainText('<script>'), '&lt;script&gt;');
});
