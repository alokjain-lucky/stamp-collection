/* Stamp collection backup (GitHub Pages): a view-only stand-in for window.claude
   that reads the collection from data/collection.json and photos from data/images/. */
(function () {
  'use strict';
  var dataP = null;
  function loadData() {
    return dataP = dataP || fetch('data/collection.json', { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error('The collection file could not be loaded (' + r.status + ').');
      return r.json();
    }).then(function (d) {
      if (d.exportedAt) {
        window.__stampsPill = 'Backup of ' + new Date(d.exportedAt).toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' });
      }
      return d;
    });
  }
  function viewOnlyErr() { var e = new Error('This backup is view only.'); e.code = 'invalid_argument'; return Promise.reject(e); }
  function rows(d, name) { return (d && d[name]) || []; }
  function snap(list) {
    return { docs: list.map(function (o) { return { id: o.id, data: function () { var x = Object.assign({}, o); delete x.id; return x; } }; }), metadata: { fromCache: false } };
  }
  function collection(name) {
    return {
      onSnapshot: function (cb, err) { loadData().then(function (d) { cb(snap(rows(d, name))); }).catch(function (e) { if (err) err(e); }); return function () {}; },
      get: function () { return loadData().then(function (d) { return snap(rows(d, name)); }); },
      doc: function (id) {
        return {
          set: viewOnlyErr, update: viewOnlyErr, delete: viewOnlyErr,
          get: function () { return loadData().then(function (d) { var o = rows(d, name).find(function (x) { return x.id === id; }); return { exists: !!o, id: id, data: function () { return o; } }; }); }
        };
      }
    };
  }
  var services = {
    db: { doc: function () { return { collection: collection }; }, collection: collection },
    user: { id: function () { return Promise.resolve('viewer'); }, can: function () { return Promise.resolve(false); } },
    downloads: { save: function (o) {
      var b = o.data instanceof Blob ? o.data : new Blob([o.data]);
      var u = URL.createObjectURL(b), a = document.createElement('a');
      a.href = u; a.download = o.filename || 'download'; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(u); }, 5000);
      return Promise.resolve();
    } },
    assets: null, sample: null
  };
  window.claude = { use: function (n) { return Promise.resolve(services[n] || null); } };
})();
