// 2.5D compositor: perspective-correct textured meshes, linear light, premultiplied half-float textures.
// Focus blur and minification share one Gaussian pyramid, so a layer can go from razor sharp to very soft smoothly.
// Build: g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC compositor.cpp -o compositor.so
#include <immintrin.h>
#include <omp.h>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <vector>
using std::vector; using std::min; using std::max;
typedef __m128 V4;
struct Level { int w, h; float sx, sy, sigma; vector<uint16_t> px; };      // sx: level px per base px; sigma in base px
struct Tex { int w = 0, h = 0; bool wrap = false; vector<Level> lv; };
static vector<Tex> T;
static inline V4 ld(const uint16_t* p) { return _mm_cvtph_ps(_mm_loadl_epi64((const __m128i*)p)); }

static void gauss(const vector<float>& in, vector<float>& out, int w, int h, float s, bool wrap) {   // separable, premultiplied RGBA
  int r = max(1, (int)std::ceil(s * 3)); vector<float> k(2 * r + 1); float sum = 0;
  for (int i = -r; i <= r; i++) sum += k[i + r] = std::exp(-.5f * i * i / (s * s));
  for (auto& x : k) x /= sum;
  vector<float> t(in.size()); out.resize(in.size());
#pragma omp parallel for schedule(static)
  for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { V4 a = _mm_setzero_ps();
      for (int i = -r; i <= r; i++) { int q = x + i; if (q < 0 || q >= w) continue; a = _mm_fmadd_ps(_mm_set1_ps(k[i + r]), _mm_loadu_ps(&in[4 * (y * w + q)]), a); }
      _mm_storeu_ps(&t[4 * (y * w + x)], a); }
#pragma omp parallel for schedule(static)
  for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { V4 a = _mm_setzero_ps();
      for (int i = -r; i <= r; i++) { int q = y + i; if (wrap) q = ((q % h) + h) % h; else if (q < 0 || q >= h) continue; a = _mm_fmadd_ps(_mm_set1_ps(k[i + r]), _mm_loadu_ps(&t[4 * (q * w + x)]), a); }
      _mm_storeu_ps(&out[4 * (y * w + x)], a); }
}
static void push(Tex& t, const vector<float>& f, int w, int h, float sigma) {
  Level l; l.w = w; l.h = h; l.sx = (float)w / t.w; l.sy = (float)h / t.h; l.sigma = sigma; l.px.resize(f.size());
#pragma omp parallel for
  for (int i = 0; i < w * h; i++) _mm_storel_epi64((__m128i*)&l.px[4 * i], _mm_cvtps_ph(_mm_loadu_ps(&f[4 * i]), 0));
  t.lv.push_back(std::move(l));
}
struct Draw { int tex, v0, nv, t0, nt, blend; float opacity, blur, r, g, b, sat; };                    // blur: sigma in output px
struct Vtx { float x, y, w, u, v, c; };                                                               // x,y output px; w = 1/depth

static inline V4 samp(const Level& l, float u, float v, bool wrap) {
  float x = u * l.w - .5f, y = v * l.h - .5f; int xi = (int)std::floor(x), yi = (int)std::floor(y); float fx = x - xi, fy = y - yi;
  auto at = [&](int X, int Y) -> V4 { if (X < 0 || X >= l.w) return _mm_setzero_ps(); if (wrap) Y = ((Y % l.h) + l.h) % l.h; else if (Y < 0 || Y >= l.h) return _mm_setzero_ps(); return ld(&l.px[4 * (size_t)(Y * l.w + X)]); };
  V4 a, b, c, d;
  if (xi >= 0 && yi >= 0 && xi < l.w - 1 && yi < l.h - 1) { const uint16_t* p = &l.px[4 * (size_t)(yi * l.w + xi)]; __m256 r0 = _mm256_cvtph_ps(_mm_loadu_si128((const __m128i*)p)), r1 = _mm256_cvtph_ps(_mm_loadu_si128((const __m128i*)(p + 4 * l.w)));
    __m256 m = _mm256_fmadd_ps(_mm256_set1_ps(fy), _mm256_sub_ps(r1, r0), r0); V4 lo = _mm256_castps256_ps128(m), hi = _mm256_extractf128_ps(m, 1); return _mm_fmadd_ps(_mm_set1_ps(fx), _mm_sub_ps(hi, lo), lo); }
  a = at(xi, yi); b = at(xi + 1, yi); c = at(xi, yi + 1); d = at(xi + 1, yi + 1); V4 FX = _mm_set1_ps(fx), FY = _mm_set1_ps(fy);
  V4 p = _mm_fmadd_ps(FX, _mm_sub_ps(b, a), a), q = _mm_fmadd_ps(FX, _mm_sub_ps(d, c), c); return _mm_fmadd_ps(FY, _mm_sub_ps(q, p), p);
}
extern "C" {
int tex_add(const float* rgba, int w, int h, int wrap) {
  Tex t; t.w = w; t.h = h; t.wrap = wrap; vector<float> cur(rgba, rgba + 4 * (size_t)w * h), b; push(t, cur, w, h, 0); int cw = w, ch = h; float sig = 0;
  // each level: blur, then halve. sigma doubles per level.
  for (int i = 0; i < 9; i++) {
    float target = .75f * (1 << i), cs = (float)w / cw, need = std::sqrt(max(1e-4f, target * target - sig * sig)) / cs; gauss(cur, b, cw, ch, need, wrap);
    if (i > 0 && min(cw, ch) >= 8) { int nw = cw / 2, nh = ch / 2; vector<float> d(4 * (size_t)nw * nh);
#pragma omp parallel for
      for (int y = 0; y < nh; y++) for (int x = 0; x < nw; x++) { float gx = (x + .5f) * cw / nw - .5f, gy = (y + .5f) * ch / nh - .5f; int X = min((int)gx, cw - 2), Y = min((int)gy, ch - 2); float fx = gx - X, fy = gy - Y; const float* p = &b[4 * (size_t)(Y * cw + X)]; for (int c = 0; c < 4; c++) d[4 * (size_t)(y * nw + x) + c] = (p[c] * (1 - fx) + p[4 + c] * fx) * (1 - fy) + (p[4 * cw + c] * (1 - fx) + p[4 * cw + 4 + c] * fx) * fy; }
      cur.swap(d); cw = nw; ch = nh; } else cur.swap(b);
    sig = target; push(t, cur, cw, ch, sig);
  }
  T.push_back(std::move(t)); return (int)T.size() - 1;
}
void tex_free_all() { T.clear(); }
// Draws the list in order into buf (W*H*4 float, premultiplied linear). Rows are split across threads.
void draw(float* buf, int W, int H, const Draw* D, int nd, const Vtx* Vs, const int* Tr) {
  const int BH = 24; int nb = (H + BH - 1) / BH;
#pragma omp parallel for schedule(dynamic, 1)
  for (int bi = 0; bi < nb; bi++) { int Y0 = bi * BH, Y1 = min(H, Y0 + BH);
    for (int di = 0; di < nd; di++) { const Draw& d = D[di]; if (d.opacity <= .0005f) continue; const Tex& t = T[d.tex]; V4 tint = _mm_setr_ps(d.r * d.opacity, d.g * d.opacity, d.b * d.opacity, d.opacity);
      for (int ti = 0; ti < d.nt; ti++) { const Vtx *a = &Vs[d.v0 + Tr[3 * (d.t0 + ti)]], *b = &Vs[d.v0 + Tr[3 * (d.t0 + ti) + 1]], *c = &Vs[d.v0 + Tr[3 * (d.t0 + ti) + 2]];
        if (a->w <= 0 || b->w <= 0 || c->w <= 0) continue; float ymin = min(a->y, min(b->y, c->y)), ymax = max(a->y, max(b->y, c->y)); if (ymax < Y0 || ymin > Y1) continue;
        float ar = (b->x - a->x) * (c->y - a->y) - (c->x - a->x) * (b->y - a->y); if (std::fabs(ar) < 1e-6f) continue; if (ar < 0) { std::swap(b, c); ar = -ar; } float ia = 1 / ar;
        // plane equations: q(x,y) = q0 + dx*x + dy*y for w, u*w, v*w, shade
        auto pl = [&](float qa, float qb, float qc, float& gx, float& gy, float& g0) { gx = ((qb - qa) * (c->y - a->y) - (qc - qa) * (b->y - a->y)) * ia; gy = ((qc - qa) * (b->x - a->x) - (qb - qa) * (c->x - a->x)) * ia; g0 = qa - gx * a->x - gy * a->y; };
        float wx, wy, w0, ux, uy, u0, vx, vy, v0, cx, cy, c0; pl(a->w, b->w, c->w, wx, wy, w0); pl(a->u * a->w, b->u * b->w, c->u * c->w, ux, uy, u0); pl(a->v * a->w, b->v * b->w, c->v * c->w, vx, vy, v0); pl(a->c, b->c, c->c, cx, cy, c0);
        const Vtx* P[3] = {a, b, c}; int ys = max(Y0, (int)std::ceil(ymin - .5f)), ye = min(Y1 - 1, (int)std::ceil(ymax - .5f) - 1);
        for (int y = ys; y <= ye; y++) { float py = y + .5f, xl = -1e9f, xr = 1e9f; bool ok = true;
          for (int e = 0; e < 3; e++) { const Vtx *p = P[e], *q = P[(e + 1) % 3]; float dy = q->y - p->y; if (dy == 0) { continue; } if (py < min(p->y, q->y) || py > max(p->y, q->y)) { /* edge does not bound this row, use half-plane */ }
            float x = p->x + (py - p->y) * (q->x - p->x) / dy; if (dy < 0) xl = max(xl, x); else xr = min(xr, x); }
          if (!ok || xr <= xl) continue; int x0 = max(0, (int)std::ceil(xl - .5f)), x1 = min(W - 1, (int)std::ceil(xr - .5f) - 1); if (x0 > x1) continue; float* o = buf + 4 * (size_t)(y * W + x0); const Level *A = nullptr, *B = nullptr; float mix = 0;
          for (int x = x0; x <= x1; x++, o += 4) { float px = x + .5f, w = w0 + wx * px + wy * py, z = 1 / w, u = (u0 + ux * px + uy * py) * z, v = (v0 + vx * px + vy * py) * z;
            if (((x - x0) & 15) == 0) { // footprint: base texels per output px
              float dux = (ux - u * wx) * z * t.w, duy = (uy - u * wy) * z * t.w, dvx = (vx - v * wx) * z * t.h, dvy = (vy - v * wy) * z * t.h, fx = dux * dux + dvx * dvx, fy = duy * duy + dvy * dvy, fp = std::sqrt(.5f * (fx + fy)); float mn = max(0.f, fp - .85f) * .5f; float s = std::sqrt(mn * mn + d.blur * d.blur * fp * fp);
              int k = 0, n = (int)t.lv.size(); while (k < n - 2 && t.lv[k + 1].sigma <= s) k++; A = &t.lv[k]; B = &t.lv[k + 1]; mix = min(1.f, max(0.f, (s - A->sigma) / (B->sigma - A->sigma))); }
            if (!t.wrap && (u < -.02f || u > 1.02f || v < -.02f || v > 1.02f)) continue;
            V4 s = samp(*A, u, v, t.wrap); if (mix > .004f) s = _mm_fmadd_ps(_mm_set1_ps(mix), _mm_sub_ps(samp(*B, u, v, t.wrap), s), s);
            float al = _mm_cvtss_f32(_mm_shuffle_ps(s, s, 0xFF)); if (al < .0004f && d.blend == 0) continue;
            if (d.sat != 1) { V4 l = _mm_dp_ps(s, _mm_setr_ps(.2627f, .678f, .0593f, 0), 0x77); s = _mm_blend_ps(_mm_fmadd_ps(_mm_set1_ps(d.sat), _mm_sub_ps(s, l), l), s, 8); }
            float sh = c0 + cx * px + cy * py; s = _mm_mul_ps(s, tint); if (sh != 1) s = _mm_mul_ps(s, _mm_setr_ps(sh, sh, sh, 1)); V4 dst = _mm_loadu_ps(o);
            if (d.blend == 0) { V4 sa = _mm_shuffle_ps(s, s, 0xFF); dst = _mm_fmadd_ps(dst, _mm_sub_ps(_mm_set1_ps(1), sa), s); }                 // over
            else if (d.blend == 1) dst = _mm_add_ps(dst, _mm_blend_ps(s, _mm_setzero_ps(), 8));                                                  // add
            else { V4 sa = _mm_shuffle_ps(s, s, 0xFF); dst = _mm_blend_ps(_mm_mul_ps(dst, _mm_add_ps(s, _mm_sub_ps(_mm_set1_ps(1), sa))), dst, 8); } // multiply
            _mm_storeu_ps(o, dst); } } } } }
}
}
