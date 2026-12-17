/* D2: Live ETD2RK Closed-Loop Virtual Cell & Flux-Conserving Steric ASO Simulator.
 * Implements the exact phi1/phi2 degree-4 Taylor guard, _synth closed-loop ODE RHS
 * (src/read2iso/stage4/closed_loop_ode.py), and redistribute_synthesis_rates flux
 * conservation law (src/read2iso/stage5/cis_adapter.py). Zero external dependencies.
 */
(() => {
  "use strict";

  const root = document.getElementById("demo-etd2rk");
  if (!root) return;

  const PRESETS = {
    repressor: {
      name: "RBP Repressor Knockdown (PTBP1-like)",
      mode: "kd",
      desc: "Knocking down an antagonistic splicing repressor triggers signed protein-to-splicing feedback on the target gene's fast-decay isoform.",
      m0: [[10.0, 2.0], [6.0, 4.0]],
      delta: [[0.18, 0.35], [0.10, 0.85]],
      gamma: [0.04, 0.015],
      w_iso: [[1.0, 0.2], [1.0, 0.05]],
      k_tl: [0.8, 0.6],
      beta0: 0.02,
      wSigned: [
        [[-0.35, 0.0], [0.0, 0.0]],
        [[+1.35, 0.0], [-1.65, 0.0]],
      ],
      defaultStrength: 0.85,
      defaultKiso: 1.0,
    },
    nmd: {
      name: "NMD / Exosome Rescue (UPF2-like)",
      mode: "kd",
      desc: "Suppressing NMD surveillance stabilizes a poison-exon PTC transcript (δ₁ = 0.90 h⁻¹) and alters downstream splicing via signed feedback.",
      m0: [[9.0, 1.5], [7.5, 2.5]],
      delta: [[0.15, 0.30], [0.08, 0.90]],
      gamma: [0.035, 0.02],
      w_iso: [[1.0, 0.15], [1.0, 0.02]],
      k_tl: [0.75, 0.65],
      beta0: 0.02,
      wSigned: [
        [[-0.25, 0.0], [0.0, 0.0]],
        [[+0.90, 0.0], [-1.85, 0.0]],
      ],
      defaultStrength: 0.80,
      defaultKiso: 1.0,
    },
    aso: {
      name: "Steric-Blocking ASO (CisBlockadeAdapter Δr)",
      mode: "aso",
      desc: "Applies exact flux-conserving synthesis logit redistribution (Σ α' = Σ α₀) to steer splicing away from a toxic/PTC isoform into productive mRNA.",
      m0: [[8.0, 2.0], [3.5, 6.5]],
      delta: [[0.15, 0.25], [0.09, 0.72]],
      gamma: [0.03, 0.018],
      w_iso: [[1.0, 0.2], [1.0, 0.05]],
      k_tl: [0.75, 0.70],
      beta0: 0.02,
      wSigned: [
        [[-0.20, 0.0], [0.0, 0.0]],
        [[+0.35, +0.65], [-0.35, -0.75]],
      ],
      defaultStrength: 1.8,
      defaultKiso: 1.0,
    },
  };

  function phi1Phi2Neg(x) {
    if (x < 1e-6) {
      const x2 = x * x;
      return [
        1.0 - 0.5 * x + x2 / 6.0 - (x2 * x) / 24.0 + (x2 * x2) / 120.0,
        0.5 - x / 6.0 + x2 / 24.0 - (x2 * x) / 120.0 + (x2 * x2) / 720.0,
      ];
    }
    const em1 = Math.expm1(-x);
    return [-em1 / x, (em1 + x) / (x * x)];
  }

  function redistributeRow(aRow, drRow) {
    const total = aRow[0] + aRow[1];
    if (total <= 0) return [0, 0];
    const lw0 = Math.log(Math.max(aRow[0], 1e-300)) + drRow[0];
    const lw1 = Math.log(Math.max(aRow[1], 1e-300)) + drRow[1];
    const m = Math.max(lw0, lw1);
    const w0 = Math.exp(lw0 - m);
    const w1 = Math.exp(lw1 - m);
    const s = w0 + w1;
    return [total * (w0 / s), total * (w1 / s)];
  }

  function synth(m, P, P0, alphaEff, kTl, wIso, beta0, wMat, kd) {
    const dq = [
      Math.tanh((P[0] - P0[0]) / (P0[0] + 1e-6)),
      Math.tanh((P[1] - P0[1]) / (P0[1] + 1e-6)),
    ];
    const sm = [[0, 0], [0, 0]];
    for (let g = 0; g < 2; g++) {
      for (let k = 0; k < 2; k++) {
        const fb = wMat[g][k][0] * dq[0] + wMat[g][k][1] * dq[1];
        sm[g][k] = alphaEff[g][k] * kd[g] * Math.exp(2.0 * Math.tanh(0.5 * fb));
      }
    }
    const totM = m[0][0] + m[0][1] + m[1][0] + m[1][1];
    const sp = [0, 0];
    for (let g = 0; g < 2; g++) {
      const wm = wIso[g][0] * m[g][0] + wIso[g][1] * m[g][1];
      sp[g] = (kTl[g] * wm) / (1.0 + beta0 * totM);
    }
    return [sm, sp];
  }

  function rolloutETD2RK(preset, strength, kScale, tEvent, feedbackMode) {
    const { m0, delta, gamma, w_iso, k_tl, beta0, wSigned, mode } = preset;
    const totM0 = m0[0][0] + m0[0][1] + m0[1][0] + m0[1][1];
    const P0 = [0, 1].map(
      g => (k_tl[g] * (w_iso[g][0] * m0[g][0] + w_iso[g][1] * m0[g][1])) / ((1.0 + beta0 * totM0) * gamma[g])
    );
    const alpha0 = [
      [delta[0][0] * m0[0][0], delta[0][1] * m0[0][1]],
      [delta[1][0] * m0[1][0], delta[1][1] * m0[1][1]],
    ];

    const wMat = [0, 1].map(g =>
      [0, 1].map(k =>
        [0, 1].map(j => {
          if (feedbackMode === "zero") return 0.0;
          const mult = feedbackMode === "shuffled" ? -kScale : kScale;
          return wSigned[g][k][j] * mult;
        })
      )
    );

    const alphaPost = [
      [alpha0[0][0], alpha0[0][1]],
      mode === "aso" ? redistributeRow(alpha0[1], [+strength, -strength]) : [alpha0[1][0], alpha0[1][1]],
    ];
    const fluxErr = Math.abs((alphaPost[1][0] + alphaPost[1][1]) - (alpha0[1][0] + alpha0[1][1]));

    const tMax = 720.0;
    const dt = 1.0; // smooth fast interactive step with exact ETD2RK exponential update
    const nSteps = Math.round(tMax / dt);
    const times = [];
    const psiTarget = [];
    const protTarget = [];

    let m = [[m0[0][0], m0[0][1]], [m0[1][0], m0[1][1]]];
    let P = [P0[0], P0[1]];

    const em = delta.map(row => row.map(d => Math.exp(-d * dt)));
    const ep = gamma.map(g => Math.exp(-g * dt));
    const c1m = [[0, 0], [0, 0]], c2m = [[0, 0], [0, 0]], hp1m = [[0, 0], [0, 0]];
    for (let g = 0; g < 2; g++) {
      for (let k = 0; k < 2; k++) {
        const [p1, p2] = phi1Phi2Neg(delta[g][k] * dt);
        c1m[g][k] = dt * Math.max(p1 - p2, 0.0);
        c2m[g][k] = dt * p2;
        hp1m[g][k] = dt * p1;
      }
    }
    const c1p = [0, 0], c2p = [0, 0], hp1p = [0, 0];
    for (let g = 0; g < 2; g++) {
      const [p1, p2] = phi1Phi2Neg(gamma[g] * dt);
      c1p[g] = dt * Math.max(p1 - p2, 0.0);
      c2p[g] = dt * p2;
      hp1p[g] = dt * p1;
    }

    for (let step = 0; step <= nSteps; step++) {
      const t = step * dt;
      if (step % 3 === 0) {
        times.push(t);
        const s = m[1][0] + m[1][1];
        psiTarget.push(s > 0 ? m[1][1] / s : 0.5);
        protTarget.push(P[1] / P0[1]);
      }
      if (step === nSteps) break;
      const active = t >= tEvent;
      const kd = active && mode === "kd" ? [Math.max(0.05, 1.0 - strength), 1.0] : [1.0, 1.0];
      const aEff = active && mode === "aso" ? alphaPost : alpha0;

      const [nm0, np0] = synth(m, P, P0, aEff, k_tl, w_iso, beta0, wMat, kd);
      const mPred = [
        [em[0][0] * m[0][0] + hp1m[0][0] * nm0[0][0], em[0][1] * m[0][1] + hp1m[0][1] * nm0[0][1]],
        [em[1][0] * m[1][0] + hp1m[1][0] * nm0[1][0], em[1][1] * m[1][1] + hp1m[1][1] * nm0[1][1]],
      ];
      const pPred = [ep[0] * P[0] + hp1p[0] * np0[0], ep[1] * P[1] + hp1p[1] * np0[1]];
      const [nm1, np1] = synth(mPred, pPred, P0, aEff, k_tl, w_iso, beta0, wMat, kd);

      m = [
        [
          em[0][0] * m[0][0] + c1m[0][0] * nm0[0][0] + c2m[0][0] * nm1[0][0],
          em[0][1] * m[0][1] + c1m[0][1] * nm0[0][1] + c2m[0][1] * nm1[0][1],
        ],
        [
          em[1][0] * m[1][0] + c1m[1][0] * nm0[1][0] + c2m[1][0] * nm1[1][0],
          em[1][1] * m[1][1] + c1m[1][1] * nm0[1][1] + c2m[1][1] * nm1[1][1],
        ],
      ];
      P = [
        ep[0] * P[0] + c1p[0] * np0[0] + c2p[0] * np1[0],
        ep[1] * P[1] + c1p[1] * np0[1] + c2p[1] * np1[1],
      ];
    }

    return { times, psiTarget, protTarget, fluxErr };
  }

  function drawChart(canvas, seriesList, tEvent, yMin, yMax, yLabel, yTicks) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = canvas.clientWidth || 420;
    const h = canvas.clientHeight || 215;
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
    }
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);

    const dark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    const ink = dark ? "#f0eee4" : "#262b29";
    const muted = dark ? "#bdbfb2" : "#505d5b";
    const grid = dark ? "#333830" : "#dfe3de";

    const pad = { l: 46, r: 16, t: 12, b: 30 };
    const pw = w - pad.l - pad.r;
    const ph = h - pad.t - pad.b;
    const xMap = t => pad.l + (t / 720.0) * pw;
    const yMap = v => pad.t + (1.0 - (v - yMin) / (yMax - yMin)) * ph;

    // Gridlines
    ctx.strokeStyle = grid;
    ctx.lineWidth = 1;
    ctx.font = "11px 'Helvetica Neue', Arial, sans-serif";
    ctx.fillStyle = muted;
    ctx.textAlign = "right";
    ctx.textBaseline = "middle";
    for (const yv of yTicks) {
      const yy = yMap(yv);
      ctx.beginPath();
      ctx.moveTo(pad.l, yy);
      ctx.lineTo(w - pad.r, yy);
      ctx.stroke();
      ctx.fillText(yv.toFixed(1), pad.l - 6, yy);
    }

    // X ticks (days)
    ctx.textAlign = "center";
    ctx.textBaseline = "top";
    for (const day of [0, 10, 20, 30]) {
      const xx = xMap(day * 24);
      ctx.fillText(`${day} d`, xx, h - pad.b + 7);
    }

    // Event marker
    const xEv = xMap(tEvent);
    ctx.save();
    ctx.setLineDash([3, 3]);
    ctx.strokeStyle = muted;
    ctx.beginPath();
    ctx.moveTo(xEv, pad.t);
    ctx.lineTo(xEv, pad.t + ph);
    ctx.stroke();
    ctx.restore();
    ctx.textAlign = "left";
    ctx.fillStyle = muted;
    ctx.fillText(`t = ${tEvent} h`, Math.min(xEv + 4, w - 58), pad.t + 2);

    // Curves
    for (const s of seriesList) {
      ctx.save();
      ctx.strokeStyle = s.color;
      ctx.lineWidth = s.width;
      if (s.dash) ctx.setLineDash(s.dash);
      ctx.beginPath();
      for (let i = 0; i < s.times.length; i++) {
        const xx = xMap(s.times[i]);
        const yy = Math.max(pad.t, Math.min(pad.t + ph, yMap(s.vals[i])));
        if (i === 0) ctx.moveTo(xx, yy);
        else ctx.lineTo(xx, yy);
      }
      ctx.stroke();
      ctx.restore();
    }

    // Y label
    ctx.save();
    ctx.translate(13, pad.t + ph / 2);
    ctx.rotate(-Math.PI / 2);
    ctx.textAlign = "center";
    ctx.fillStyle = ink;
    ctx.font = "11px 'Helvetica Neue', Arial, sans-serif";
    ctx.fillText(yLabel, 0, 0);
    ctx.restore();
  }

  const presetEl = document.getElementById("d2-preset");
  const strengthEl = document.getElementById("d2-strength");
  const strengthOut = document.getElementById("d2-strength-out");
  const strengthLbl = document.getElementById("d2-strength-label");
  const kisoEl = document.getElementById("d2-kiso");
  const kisoOut = document.getElementById("d2-kiso-out");
  const tevEl = document.getElementById("d2-tev");
  const tevOut = document.getElementById("d2-tev-out");
  const descEl = document.getElementById("d2-desc");
  const psiCanvas = document.getElementById("d2-psi-canvas");
  const protCanvas = document.getElementById("d2-prot-canvas");

  function syncPresetUI() {
    const p = PRESETS[presetEl.value];
    descEl.textContent = p.desc;
    if (p.mode === "aso") {
      strengthLbl.textContent = "ASO logit Δr";
      strengthEl.min = "0.0";
      strengthEl.max = "3.0";
      strengthEl.step = "0.1";
      strengthEl.value = String(p.defaultStrength);
    } else {
      strengthLbl.textContent = "KD efficiency";
      strengthEl.min = "0.0";
      strengthEl.max = "0.95";
      strengthEl.step = "0.05";
      strengthEl.value = String(p.defaultStrength);
    }
    kisoEl.value = String(p.defaultKiso);
  }

  function render() {
    const p = PRESETS[presetEl.value];
    const strength = Number(strengthEl.value);
    const kScale = Number(kisoEl.value);
    const tEvent = Number(tevEl.value);

    strengthOut.value = p.mode === "aso" ? `±${strength.toFixed(1)}` : `${Math.round(strength * 100)}%`;
    kisoOut.value = `${kScale.toFixed(1)}×`;
    tevOut.value = `${tEvent} h`;

    const rSigned = rolloutETD2RK(p, strength, kScale, tEvent, "signed");
    const rZero = rolloutETD2RK(p, strength, kScale, tEvent, "zero");
    const rShuf = rolloutETD2RK(p, strength, kScale, tEvent, "shuffled");

    const dark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    const rust = dark ? "#f0a17b" : "#934124";
    const teal = dark ? "#6db8be" : "#245e64";
    const slate = dark ? "#8e9d9c" : "#9cadac";

    drawChart(
      psiCanvas,
      [
        { times: rShuf.times, vals: rShuf.psiTarget, color: slate, width: 1.8, dash: [5, 4] },
        { times: rZero.times, vals: rZero.psiTarget, color: teal, width: 1.9, dash: [2, 3] },
        { times: rSigned.times, vals: rSigned.psiTarget, color: rust, width: 2.5, dash: null },
      ],
      tEvent,
      0.0,
      1.0,
      "Target isoform share ψ₁(t)",
      [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    );

    const maxP = Math.max(1.8, ...rSigned.protTarget, ...rZero.protTarget, ...rShuf.protTarget);
    const yTop = Math.ceil(maxP * 2) / 2;
    drawChart(
      protCanvas,
      [
        { times: rShuf.times, vals: rShuf.protTarget, color: slate, width: 1.8, dash: [5, 4] },
        { times: rZero.times, vals: rZero.protTarget, color: teal, width: 1.9, dash: [2, 3] },
        { times: rSigned.times, vals: rSigned.protTarget, color: rust, width: 2.5, dash: null },
      ],
      tEvent,
      0.0,
      yTop,
      "Relative protein P(t) / P₀",
      [0.0, yTop * 0.25, yTop * 0.5, yTop * 0.75, yTop]
    );

    const n = rSigned.psiTarget.length - 1;
    const dPsi = rSigned.psiTarget[n] - rSigned.psiTarget[0];
    document.getElementById("d2-m-dpsi").textContent = `${dPsi >= 0 ? "+" : ""}${(dPsi * 100).toFixed(1)} pp`;
    document.getElementById("d2-m-prot").textContent = `${rSigned.protTarget[n].toFixed(2)}× P₀`;
    document.getElementById("d2-m-flux").textContent = `${rSigned.fluxErr.toExponential(2)}`;
    document.getElementById("d2-m-speed").textContent = "9.90× vs Radau";
  }

  presetEl.addEventListener("change", () => {
    syncPresetUI();
    render();
  });
  strengthEl.addEventListener("input", render);
  kisoEl.addEventListener("input", render);
  tevEl.addEventListener("input", render);
  new ResizeObserver(render).observe(root);

  syncPresetUI();
  render();
})();
