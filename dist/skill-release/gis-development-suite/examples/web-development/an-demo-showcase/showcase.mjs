/** Pure-ESM showcase state & Canvas/SVG reduced-motion helpers for AN-DEMO. */

export function resolveMotionMode({ prefersReducedMotion = false, userPaused = false, canvasSupported = true } = {}) {
  const paused = Boolean(prefersReducedMotion || userPaused);
  return {
    renderer: canvasSupported ? 'canvas2d' : 'svg-fallback',
    animate: !paused && Boolean(canvasSupported),
    paused,
    fallbackActive: !canvasSupported,
  };
}

export function stepParticles(particles, width, height, { animate = true } = {}) {
  if (!animate) return particles.map((p) => ({ ...p }));
  return particles.map((p) => {
    let x = p.x + p.vx;
    let y = p.y + p.vy;
    let vx = p.vx;
    let vy = p.vy;
    if (x < 0 || x > width) vx = -vx;
    if (y < 0 || y > height) vy = -vy;
    x = Math.max(0, Math.min(width, x));
    y = Math.max(0, Math.min(height, y));
    return { ...p, x, y, vx, vy };
  });
}

export function escapePlainText(value) {
  return String(value).replace(/[&<>"']/g, (ch) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[ch]));
}
