/* Offline orthographic isoform point cloud. Coordinates and outcomes come from build_embedding_views.py. */
(() => {
  "use strict";
  const {iso} = embeddingData;
  const byId = id => document.getElementById(id);
  const neutral = [217, 212, 201];
  function shiftColor(value) {
    if (value === null) return "#727b83";
    const end = value < 0 ? [36, 91, 165] : [173, 49, 49];
    const blend = Math.min(1, Math.abs(value) / 20);
    return "rgb(" + end.map((v, i) => Math.round(neutral[i] + blend * (v - neutral[i]))).join(",") + ")";
  }
  const isoColors = iso.map(p => shiftColor(p[6]));

  function line(ctx, a, b, color, width = 1) {
    ctx.strokeStyle = color;
    ctx.lineWidth = width;
    ctx.beginPath();
    ctx.moveTo(a[0], a[1]);
    ctx.lineTo(b[0], b[1]);
    ctx.stroke();
  }
  function dot(ctx, p, color, size, hollow = false) {
    ctx.beginPath();
    ctx.arc(p[0], p[1], size, 0, 2 * Math.PI);
    if (hollow) {
      ctx.strokeStyle = color;
      ctx.lineWidth = .8;
      ctx.stroke();
    } else {
      ctx.fillStyle = color;
      ctx.fill();
    }
  }

  function camera(sectionId, ids, getRadius, render) {
    const section = byId(sectionId);
    const canvases = ids.map(byId);
    const zoom = section.querySelector(".plot-zoom");
    let yaw = .34;
    let pitch = -.22;
    let frame = 0;
    function paint() {
      frame = 0;
      const sy = Math.sin(yaw), cy = Math.cos(yaw), sp = Math.sin(pitch), cp = Math.cos(pitch);
      const radius = getRadius();
      canvases.forEach((canvas, panel) => {
        const width = canvas.clientWidth, height = canvas.clientHeight;
        if (!width || !height) return;
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        const pw = Math.round(width * dpr), ph = Math.round(height * dpr);
        if (canvas.width !== pw || canvas.height !== ph) {
          canvas.width = pw;
          canvas.height = ph;
        }
        const ctx = canvas.getContext("2d");
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        ctx.clearRect(0, 0, width, height);
        const scale = .46 * Math.min(width, height) * Number(zoom.value) / radius;
        const project = (x,y,z) => {
          const depth = -sy * x + cy * z;
          return [width / 2 + scale * (cy*x + sy*z),
                  height / 2 - scale * (cp*y - sp*depth), sp*y + cp*depth];
        };
        const origin = project(0,0,0);
        const axes = [[1,0,0], [0,1,0], [0,0,1]];
        for (const axis of axes) {
          const ray = axis.map(n => n * radius * .86);
          line(ctx, project(...ray.map(n => -n)), project(...ray), "#d6d6ce");
        }
        render(ctx, project, panel);
        // A fixed orientation key stays visible at every zoom level.
        const key = [33, height-31];
        ctx.font = "10px system-ui";
        ctx.textAlign = "center";
        axes.forEach((axis, i) => {
          const v = project(...axis);
          const dx = (v[0]-origin[0])/scale, dy = (v[1]-origin[1])/scale;
          line(ctx, key, [key[0]+17*dx, key[1]+17*dy], "#777b76");
          ctx.fillStyle = "#3d4542";
          ctx.fillText(String(i+1), key[0]+25*dx, key[1]+25*dy+3);
        });
        ctx.textAlign = "start";
      });
    }
    function draw() {
      if (!frame) frame = requestAnimationFrame(paint);
    }
    function rotate(dx,dy) {
      yaw += dx;
      pitch = Math.max(-1.55, Math.min(1.55, pitch + dy));
      draw();
    }
    const observer = new ResizeObserver(draw);
    for (const canvas of canvases) {
      observer.observe(canvas);
      let pointer = null;
      canvas.addEventListener("pointerdown", e => {
        if (!e.isPrimary || e.button !== 0) return;
        canvas.setPointerCapture(e.pointerId);
        pointer = [e.clientX, e.clientY];
      });
      canvas.addEventListener("pointermove", e => {
        if (!pointer || !canvas.hasPointerCapture(e.pointerId)) return;
        rotate((e.clientX-pointer[0])*.009, (e.clientY-pointer[1])*.009);
        pointer = [e.clientX,e.clientY];
      });
      canvas.addEventListener("lostpointercapture", () => { pointer = null; });
      canvas.addEventListener("keydown", e => {
        const turn = {ArrowLeft:[-.13,0],ArrowRight:[.13,0],ArrowUp:[0,-.13],ArrowDown:[0,.13]}[e.key];
        if (turn) { e.preventDefault(); rotate(...turn); }
      });
    }
    section.querySelector(".reset-view").addEventListener("click", () => {
      yaw = .34; pitch = -.22; zoom.value = zoom.defaultValue; draw();
    });
    zoom.addEventListener("input", draw);
    draw();
    return draw;
  }

  function drawCloud(ctx, projected, colors, radius) {
    projected.sort((a,b) => a[2]-b[2]);
    for (const [x,y,,index,masked] of projected) {
      ctx.globalAlpha = masked ? .60 : .78;
      dot(ctx, [x,y], colors[index], masked ? radius + .25 : radius, masked);
    }
    ctx.globalAlpha = 1;
  }
  function maximumRadius(rows, offsets) {
    return rows.reduce((max, row) => {
      for (const j of offsets) max = Math.max(max, Math.hypot(row[j],row[j+1],row[j+2]));
      return max;
    }, .01);
  }

  const morph = byId("cloud-morph");
  const cloudRadius = maximumRadius(iso,[0,3]);
  const drawIso = camera("embedding-cloud", ["cloud-canvas"], () => cloudRadius, (ctx, project) => {
    const t = Number(morph.value), a = 1-t;
    const positions = iso.map((p,i) => [
      ...project(a*p[0]+t*p[3], a*p[1]+t*p[4], a*p[2]+t*p[5]), i, p[6] === null
    ]);
    drawCloud(ctx, positions, isoColors, 1.8);
  });
  morph.addEventListener("input", () => {
    byId("morph-value").value = Number(morph.value).toFixed(2);
    drawIso();
  });
})();
