/* Shared 3D helpers for the Mathematical Statistics II decks. Plain JS: works from a URL and from a file. */
window.S3 = (function () {
  const RED = "#8b2635", BLUE = "#8ba3c7", DARK = "#14130f", GOLD = "#d99a00";
  const seq = (a, b, n) => Array.from({length: n + 1}, (_, i) => a + (b - a) * i / n);
  const cfg = {displayModeBar: false, responsive: false, scrollZoom: false};
  const cam = {eye: {x: 1.12, y: -1.16, z: 0.68}, center: {x: 0, y: 0, z: -0.1}};
  const ax = (t, o) => Object.assign({title: {text: t, font: {size: 20}}, tickfont: {size: 15}, nticks: 5}, o || {});
  // keep a finger on the plot from turning the slide
  function hold(el) {
    ["pointerdown", "touchstart", "touchmove", "mousedown", "wheel", "keydown"]
      .forEach(e => el.addEventListener(e, v => v.stopPropagation(), {passive: true}));
  }
  function layout3(xt, yt, zt, zmax, o) {
    o = o || {};
    return {width: o.w || 660, height: o.h || 430, margin: {l: 0, r: 0, t: 0, b: 0}, showlegend: false,
      paper_bgcolor: "rgba(0,0,0,0)", uirevision: "keep",
      scene: {xaxis: ax(xt, o.x), yaxis: ax(yt, o.y), zaxis: ax(zt, {range: [0, zmax], nticks: 4}),
              camera: o.camera || cam, aspectmode: "manual", aspectratio: {x: 1.1, y: 1.1, z: 0.75}}};
  }
  function layout2(xt, yt, xr, ymax, o) {
    o = o || {};
    return {width: o.w || 470, height: o.h || 430, margin: {l: 62, r: 10, t: 12, b: 58}, showlegend: false,
      paper_bgcolor: "rgba(0,0,0,0)", plot_bgcolor: "rgba(0,0,0,0)",
      xaxis: {title: {text: xt, font: {size: 20}}, tickfont: {size: 18}, range: xr, fixedrange: true},
      yaxis: {title: {text: yt, font: {size: 20}}, tickfont: {size: 18}, range: [0, ymax], fixedrange: true}};
  }
  const surface = (x, y, f, o) => Object.assign({type: "surface", x, y, z: y.map(b => x.map(a => f(a, b))),
    showscale: false, opacity: 0.75, hoverinfo: "skip", colorscale: [[0, "#dfe6f1"], [1, "#4f74a8"]],
    contours: {x: {show: false}, y: {show: false}, z: {show: false}}}, o || {});
  // vertical sheet standing on the line (px, py), with top height pz
  const sheet = (px, py, pz, color, op) => ({type: "surface", x: [px, px], y: [py, py], z: [px.map(() => 0), pz],
    showscale: false, opacity: op || 0.85, hoverinfo: "skip", colorscale: [[0, color], [1, color]],
    lighting: {ambient: 1, diffuse: 0}});
  const line3 = (x, y, z, color, w) => ({type: "scatter3d", mode: "lines", x, y, z,
    line: {color, width: w || 8}, hoverinfo: "skip"});
  // one box per bar, merged into a single mesh
  function bars(cells, w, color, op) {
    const x = [], y = [], z = [], i = [], j = [], k = [];
    cells.forEach(c => {
      const o = x.length;
      [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(s => { x.push(c.x + s[0] * w); y.push(c.y + s[1] * w); z.push(0); });
      [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(s => { x.push(c.x + s[0] * w); y.push(c.y + s[1] * w); z.push(c.h); });
      [[4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]]
        .forEach(t => { i.push(o + t[0]); j.push(o + t[1]); k.push(o + t[2]); });
    });
    return {type: "mesh3d", x, y, z, i, j, k, color, opacity: op || 1, flatshading: true, hoverinfo: "skip"};
  }
  return {RED, BLUE, DARK, GOLD, seq, cfg, hold, layout3, layout2, surface, sheet, line3, bars};
})();
