async () => {
  await document.fonts.ready;
  window.scrollTo(0, 0);
  const vw = document.documentElement.clientWidth;
  const over = [...document.querySelectorAll('.page *')].filter(e => e.getBoundingClientRect().right > vw + 2 && !e.closest('.voice')).map(e => e.tagName + '.' + e.className).slice(0, 5);
  const els = [...document.querySelectorAll('main > *, .page > footer')];
  const bgs = els.map(e => getComputedStyle(e).backgroundColor);
  const rep = bgs.map((b, i) => i && b === bgs[i - 1] ? i : null).filter(x => x !== null);
  const words = [...document.querySelectorAll('.sg')].map(sg => {
    const next = sg.closest('section').nextElementSibling;
    return sg.textContent + ' gap=' + Math.round(next.getBoundingClientRect().top - sg.getBoundingClientRect().bottom) + ' mb=' + getComputedStyle(sg).marginBlockEnd + ' right=' + Math.round(sg.getBoundingClientRect().right) + '/' + vw;
  });
  return { page: location.pathname.split('/').pop(), over, rep, words, cur: document.querySelector('[aria-current]')?.textContent || null, h1: document.querySelectorAll('h1').length, scrollW: document.documentElement.scrollWidth };
}
