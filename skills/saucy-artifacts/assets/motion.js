/* Saucy artifacts motion toolbox (revised 2026-12-12).
   Paste what you need at the end of <body>, after:
   <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
   <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
   This is a toolbox, not a layout: the page's look is invented per subject.

   Rules baked in:
   - one owner per element: reveal() skips anything marked [data-anim] and anything inside it;
     components with their own motion carry data-anim.
   - transform, opacity, clip-path and strokeDashoffset only. Never left/top/width/height.
   - wrapping rows rise and fade, never fly in sideways.
   - content is complete at rest: from() + immediateRender:false, nothing hidden in CSS. */
{
  const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (window.gsap && !reduce) {
    gsap.registerPlugin(ScrollTrigger);
    const on = (el, start) => ({trigger: el, start: start || 'top 85%', once: true});
    const owned = el => el.closest('[data-anim]');

    // Split a heading into words that rise from a mask (call before the hero timeline)
    const splitWords = h => {
      h.innerHTML = h.textContent.trim().split(/\s+/).map(w =>
        '<span style="display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em"><span class="w" style="display:inline-block">' + w + '</span></span>').join(' ');
      return h.querySelectorAll('.w');
    };

    // Generic gentle reveal for plain blocks; skips components that own their motion
    const reveal = (sel, vars) => document.querySelectorAll(sel).forEach(box => {
      if (owned(box)) return;
      const kids = [...box.children].filter(k => !k.matches('[data-anim]'));
      if (!kids.length) return;
      gsap.from(kids, Object.assign({y: 18, opacity: 0, duration: .6, stagger: .07, ease: 'power3.out',
        immediateRender: false, scrollTrigger: on(box)}, vars || {}));
    });

    // A wrapping row (chips, pills, equation terms): rise + fade, small stagger, no overshoot
    const row = (el, vars) => gsap.from(el.children, Object.assign({y: 14, opacity: 0, duration: .5, stagger: .06,
      ease: 'power3.out', immediateRender: false, scrollTrigger: on(el)}, vars || {}));

    // Count-up: final value is already in the HTML
    const countUp = el => {
      const end = parseFloat(el.dataset.count), dec = +(el.dataset.decimals || 0), suf = el.dataset.suffix || '', o = {v: 0};
      ScrollTrigger.create(Object.assign(on(el), {onEnter() {
        gsap.to(o, {v: end, duration: 1.2, ease: 'power2.out', onUpdate() {
          el.textContent = o.v.toLocaleString('fr-FR', {minimumFractionDigits: dec, maximumFractionDigits: dec}) + suf; }});
      }}));
    };

    // Bars grow with scaleX (set transform-origin:left in CSS)
    const grow = bars => gsap.from(bars, {scaleX: 0, duration: .9, stagger: .08, ease: 'power3.out',
      immediateRender: false, scrollTrigger: on(bars[0] || bars)});

    // SVG paths draw themselves; pass scrub:true to tie drawing to scroll
    const draw = (path, scrub) => {
      const len = path.getTotalLength ? path.getTotalLength() : 0; if (!len) return;
      gsap.fromTo(path, {strokeDasharray: len, strokeDashoffset: len}, {strokeDashoffset: 0, ease: scrub ? 'none' : 'power2.inOut',
        duration: 1.2, immediateRender: false,
        scrollTrigger: scrub ? {trigger: path.ownerSVGElement, start: 'top 80%', end: 'bottom 60%', scrub: true} : on(path.ownerSVGElement)});
    };

    // Clip reveal for an image or a big block (wipes up from the bottom)
    const wipe = el => gsap.from(el, {clipPath: 'inset(100% 0 0 0)', duration: .9, ease: 'expo.out',
      immediateRender: false, scrollTrigger: on(el)});

    window.saucy = {on, splitWords, reveal, row, countUp, grow, draw, wipe};
  }
}
