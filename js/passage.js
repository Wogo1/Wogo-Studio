// Le passage: keep only the pair of surfaces that belongs to this navigation.
// A page's own header carries its slug; a folder carries the slug of the page it opens.
(function () {
  var slug = function (url) {
    var file = new URL(url, location.href).pathname.split('/').pop();
    return file.replace(/\.html$/, '') || 'index';
  };
  var here = slug(location.href);
  var mark = function (keep) {
    document.querySelectorAll('[data-passage]').forEach(function (el) {
      el.toggleAttribute('data-passage-off', !keep(el.dataset.passage));
    });
  };

  addEventListener('pageswap', function (e) {
    if (!e.viewTransition || !e.activation) return;
    var to = slug(e.activation.entry.url);
    mark(function (key) { return key === here || key === to; });
  });

  addEventListener('pagereveal', function (e) {
    var from = navigation.activation && navigation.activation.from;
    var origin = from ? slug(from.url) : null;
    var ownHeader = document.querySelector('[data-passage="' + here + '"]');
    mark(function (key) { return key === here || (!ownHeader && key === origin); });
  });
})();
