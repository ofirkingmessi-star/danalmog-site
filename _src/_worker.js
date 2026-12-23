// אייפון מנגן סרטון רק כשהשרת יודע לשלוח חלק מהקובץ (206). Cloudflare Pages לא עושה את זה לבד, אז זה קורה כאן
export default {
  async fetch(req, env) {
    const res = await env.ASSETS.fetch(new Request(req.url, { method: req.method, headers: without(req.headers) }));
    if (!new URL(req.url).pathname.endsWith('.mp4') || res.status !== 200) return res;
    const h = new Headers(res.headers);
    h.set('Accept-Ranges', 'bytes');
    const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('Range') || '');
    if (req.method !== 'GET' || !m || (!m[1] && !m[2])) return new Response(res.body, { status: 200, headers: h });
    const buf = await res.arrayBuffer(), n = buf.byteLength;
    const a = m[1] ? +m[1] : Math.max(0, n - +m[2]);
    const b = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1;
    if (a > b) { h.set('Content-Range', 'bytes */' + n); h.delete('Content-Length'); return new Response(null, { status: 416, headers: h }); }
    h.set('Content-Range', `bytes ${a}-${b}/${n}`);
    h.set('Content-Length', String(b - a + 1));
    return new Response(buf.slice(a, b + 1), { status: 206, headers: h });
  }
};
function without(headers) { const h = new Headers(headers); if (h.has('Range')) { h.delete('Range'); h.delete('If-Range'); h.delete('If-None-Match'); h.delete('If-Modified-Since'); } return h; }
