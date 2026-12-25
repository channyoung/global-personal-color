// Runs for "/" only: sends each visitor to the home page in their language. Every other address is a plain file.
const LANGS = ['ko', 'en', 'ja', 'es', 'zh', 'de', 'pt'];
export function pick(header) {
  return (header || '').split(',').map(p => { const [t, q] = p.trim().split(';q='); return [t.slice(0, 2).toLowerCase(), q === undefined ? 1 : +q || 0]; }).sort((a, b) => b[1] - a[1]).map(p => p[0]).find(l => LANGS.includes(l)) || 'en';
}
export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    if (u.pathname !== '/') return env.ASSETS.fetch(req);
    return new Response(null, {status: 302, headers: {location: `/${pick(req.headers.get('accept-language'))}/${u.search}`, vary: 'Accept-Language', 'cache-control': 'private, no-store'}});
  }
};
