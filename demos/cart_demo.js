/* D3: Live CAR-T Oriented Membrane Topology & Disaggregated Safety Card Viewer.
 * Reads verified M18B Stratum B clinical targets and GTEx v10 / HPA / OpenTargets
 * safety cards from window.cartDemoData (demos/cart_data.js).
 */
(() => {
  "use strict";

  const root = document.getElementById("demo-cart");
  const data = window.cartDemoData;
  if (!root || !Array.isArray(data) || !data.length) return;

  const targetSel = document.getElementById("d3-target");
  const betaEl = document.getElementById("d3-beta");
  const betaOut = document.getElementById("d3-beta-out");
  const svgWrap = document.getElementById("d3-svg-wrap");
  const slidersEl = document.getElementById("d3-iso-sliders");
  const summaryEl = document.getElementById("d3-topology-summary");
  const safetyEl = document.getElementById("d3-safety-panels");

  // Default order puts MS4A1 (CD20 parity flip), TNFRSF17 (BCMA soluble decoy), CD38 (Type II), GPC3 (GPI abstain) first
  const priority = ["MS4A1", "TNFRSF17", "CD38", "EGFR", "CD276", "GPC3"];
  const ordered = [
    ...priority.map(g => data.find(d => d.gene === g)).filter(Boolean),
    ...data.filter(d => !priority.includes(d.gene)),
  ];

  const LABEL_HINT = {
    MS4A1: "MS4A1 (CD20 · 4-TM parity flip)",
    TNFRSF17: "TNFRSF17 (BCMA · sBCMA decoy)",
    CD38: "CD38 (Type II · sCD38 decoy)",
    EGFR: "EGFR (EGFRvIII / sEGFR decoy)",
    CD276: "CD276 (B7-H3 · 4Ig/2Ig/sB7H3)",
    GPC3: "GPC3 (GPI-anchored · ABSTAIN)",
    CD44: "CD44 (CD44v6 · variable exon)",
    ERBB2: "ERBB2 (HER2 · d16HER2 / Herstatin)",
    FAS: "FAS (mFas / sFas ΔEx6 decoy)",
    GPRC5D: "GPRC5D (7-TM · trunc escape)",
    PDCD1: "PDCD1 (PD-1 · sPD1 ΔEx3 decoy)",
    ROR1: "ROR1 (FL / soluble tROR1)",
  };

  ordered.forEach(item => {
    const opt = document.createElement("option");
    opt.value = item.gene;
    opt.textContent = LABEL_HINT[item.gene] || item.gene;
    targetSel.appendChild(opt);
  });

  let weights = [];

  function resolveSigma0(topo) {
    if (topo.is_type_ii || topo.n_terminal_side === "intracellular") return -1;
    return +1;
  }

  function scoreIsoform(target, iso) {
    const topo = target.topology;
    if (topo.has_gpi_anchor) return { abstained: true, reason: "GPI_ANCHOR_UNMODELED" };

    const baseTm = topo.tm_spans.slice();
    const activeTm = iso.drop_all_tm ? [] : baseTm.slice(iso.drop_first_n_tm || 0);
    const hasSp = iso.force_sp ? true : (iso.drop_sp ? false : topo.has_signal_peptide);
    const sigma0 = resolveSigma0(topo);

    // Compute n_TM upstream of epitope midpoint
    const epMid = 0.5 * (target.epitope.start_1based + target.epitope.end_1based);
    const nTmBefore = activeTm.filter(span => span[1] < epMid).length;
    const phi = sigma0 * (nTmBefore % 2 === 0 ? 1 : -1);

    let eSurf = 0.0;
    let dSol = 0.0;
    if (activeTm.length === 0) {
      if (hasSp) {
        dSol = Math.min(1.0, Math.max(0.0, iso.decoy_bind || iso.retained_ep));
      } else {
        eSurf = 0.0;
        dSol = 0.0;
      }
    } else {
      const ecAccess = phi > 0 ? 1.0 : 0.0;
      eSurf = ecAccess * iso.retained_ep * (1.0 - iso.er_risk);
    }
    const rHidden = Math.max(0.0, 1.0 - eSurf - dSol);
    return { abstained: false, activeTm, phi, hasSp, eSurf, dSol, rHidden };
  }

  function renderMembraneSVG(target, dominantIso, scored) {
    const dark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    const ink = dark ? "#f0eee4" : "#262b29";
    const muted = dark ? "#bdbfb2" : "#505d5b";
    const teal = dark ? "#6db8be" : "#245e64";
    const rust = dark ? "#f0a17b" : "#934124";
    const bilayer = dark ? "#3a2e26" : "#f1e5d8";
    const bilayerEdge = dark ? "#6b5546" : "#d4c0a8";

    let body = "";
    if (scored.abstained) {
      body = `
        <rect x="14" y="64" width="372" height="24" fill="${bilayer}" stroke="${bilayerEdge}" />
        <line x1="200" y1="64" x2="200" y2="42" stroke="${rust}" stroke-width="2.5" stroke-dasharray="4 3" />
        <circle cx="200" cy="34" r="14" fill="none" stroke="${rust}" stroke-width="2.2" />
        <text x="200" y="38" text-anchor="middle" font-size="10" font-weight="700" fill="${rust}">GPI</text>
        <text x="200" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="${rust}">EXPLICIT ABSTENTION: GPI_ANCHOR_UNMODELED (0 silent zero-fills)</text>
      `;
    } else {
      const nTm = scored.activeTm.length;
      const helixColor = scored.eSurf > 0.35 ? teal : rust;
      let helices = "";
      if (nTm > 0) {
        const spacing = Math.min(34, 210 / nTm);
        const startX = 200 - ((nTm - 1) * spacing) / 2;
        for (let i = 0; i < nTm; i++) {
          const x = startX + i * spacing;
          helices += `<rect x="${(x - 7).toFixed(1)}" y="59" width="14" height="34" rx="4" fill="${helixColor}" stroke="${ink}" stroke-width="1" />`;
        }
        const epX = startX + Math.min(nTm - 1, Math.floor(nTm / 2)) * spacing + (nTm > 1 ? spacing * 0.35 : 0);
        if (scored.phi > 0) {
          helices += `<path d="M ${(epX - 18).toFixed(1)} 59 Q ${epX.toFixed(1)} 22 ${(epX + 18).toFixed(1)} 59" fill="none" stroke="${helixColor}" stroke-width="2.4" />`;
          if (dominantIso.retained_ep > 0.25) {
            helices += `<circle cx="${epX.toFixed(1)}" cy="38" r="5.5" fill="${rust}" />`;
            helices += `<text x="${epX.toFixed(1)}" y="24" text-anchor="middle" font-size="9.5" font-weight="700" fill="${teal}">Epitope EC (Φ = +1)</text>`;
          } else {
            helices += `<text x="${epX.toFixed(1)}" y="24" text-anchor="middle" font-size="9.5" font-weight="700" fill="${rust}">Epitope skipped/deleted</text>`;
          }
        } else {
          helices += `<path d="M ${(epX - 18).toFixed(1)} 93 Q ${epX.toFixed(1)} 126 ${(epX + 18).toFixed(1)} 93" fill="none" stroke="${rust}" stroke-width="2.4" />`;
          helices += `<circle cx="${epX.toFixed(1)}" cy="111" r="5.5" fill="${rust}" />`;
          helices += `<text x="${epX.toFixed(1)}" y="131" text-anchor="middle" font-size="9.5" font-weight="700" fill="${rust}">Parity flip: Epitope IC (Φ = −1, hidden)</text>`;
        }
      } else if (scored.dSol > 0) {
        helices += `<path d="M 168 42 Q 200 18 232 42" fill="none" stroke="${rust}" stroke-width="2.6" />`;
        helices += `<circle cx="200" cy="30" r="5.5" fill="${rust}" />`;
        helices += `<text x="200" y="16" text-anchor="middle" font-size="9.5" font-weight="700" fill="${rust}">TM-less soluble decoy (secreted sink)</text>`;
      } else {
        helices += `<path d="M 172 112 Q 200 130 228 112" fill="none" stroke="${muted}" stroke-width="2.4" stroke-dasharray="4 3" />`;
        helices += `<text x="200" y="132" text-anchor="middle" font-size="9.5" font-weight="700" fill="${muted}">Intracellular / ER-retained (0 TM, no SP)</text>`;
      }
      body = `
        <rect x="14" y="64" width="372" height="24" fill="${bilayer}" stroke="${bilayerEdge}" />
        <text x="22" y="57" font-size="9" font-weight="700" fill="${teal}">EXTRACELLULAR ↑</text>
        <text x="22" y="102" font-size="9" fill="${muted}">INTRACELLULAR ↓</text>
        <text x="378" y="57" text-anchor="end" font-size="9" fill="${muted}">Dominant: ${dominantIso.id}</text>
        ${helices}
      `;
    }

    svgWrap.innerHTML = `<svg viewBox="0 0 400 142" role="img" aria-label="Membrane topology diagram for ${target.gene}">${body}</svg>`;
  }

  function renderSafetyCard(target) {
    const s = target.safety;
    const maxTpm = Math.max(10, s.gtex_max_vital_tpm);
    const vitalRows = s.gtex_top_vitals
      .map(([tissue, tpm]) => {
        const pct = Math.min(100, (tpm / maxTpm) * 100);
        return `
          <div class="d3-tpm-row">
            <span title="${tissue}">${tissue.slice(0, 18)}</span>
            <div class="d3-tpm-track"><div class="d3-tpm-fill" style="width:${pct.toFixed(1)}%"></div></div>
            <span style="text-align:right;font-family:var(--mono)">${tpm.toFixed(1)}</span>
          </div>`;
      })
      .join("");

    const flagPills = s.risk_flags.length
      ? s.risk_flags.map(f => `<span class="d3-pill">${f}</span>`).join("")
      : `<span class="d3-pill">No high vital-organ flag</span>`;

    safetyEl.innerHTML = `
      <div class="d3-safety-sub ${s.gtex_max_vital_tpm >= 10 ? "warn" : ""}">
        <h4>1. GTEx v10 Vital-Organ Expression (54 tissues)</h4>
        <div>Peak vital organ: <strong>${s.gtex_top_vital.replace(/_/g, " ")}</strong> (${s.gtex_max_vital_tpm} TPM)</div>
        ${vitalRows}
      </div>
      <div class="d3-safety-sub">
        <h4>2. Human Protein Atlas (HPA) Localization</h4>
        <div>Plasma membrane confirmed: <strong>${s.hpa_membrane ? "Yes" : "No"}</strong> · Secreted annotated: <strong>${s.hpa_secreted ? "Yes" : "No"}</strong></div>
        <div>Specificity: ${s.hpa_specificity} · Locations: ${(s.hpa_locations || []).join(", ") || "n/a"}</div>
      </div>
      <div class="d3-safety-sub ${s.ot_liabilities > 0 ? "warn" : ""}">
        <h4>3. OpenTargets Clinical &amp; Constraint</h4>
        <div>Max clinical phase: <strong>${s.ot_phase ?? "Preclinical"}</strong> · gnomAD LOEUF: <strong>${s.ot_loeuf ?? "n/a"}</strong></div>
        <div>Safety liabilities: <strong>${s.ot_liabilities}</strong> · Vital tox flags: <strong>${s.ot_vital_tox}</strong></div>
        <div class="d3-pill-row">
          <span class="d3-pill forbidden">scalar_collapse_forbidden: true</span>
          <span class="d3-pill">Mantri 2026: UNRESOLVED</span>
          ${flagPills}
        </div>
      </div>
    `;
  }

  function updateTarget() {
    const target = ordered.find(d => d.gene === targetSel.value) || ordered[0];
    // Start with 100% canonical or mixed default
    weights = target.isoforms.map((_, idx) => (idx === 0 ? 0.65 : (0.35 / Math.max(1, target.isoforms.length - 1))));
    if (target.isoforms.length === 1) weights = [1.0];

    slidersEl.innerHTML = "";
    target.isoforms.forEach((iso, idx) => {
      const row = document.createElement("div");
      row.className = "d3-iso-row";
      row.innerHTML = `
        <div>
          <span class="d3-iso-tag">${iso.id}</span>
          <span class="d3-iso-kind">${iso.kind.replace(/_/g, " ")}</span>
        </div>
        <input type="range" min="0" max="1" step="0.05" value="${weights[idx].toFixed(2)}" data-idx="${idx}" aria-label="Weight for ${iso.id}">
        <output data-out="${idx}">${(weights[idx] * 100).toFixed(0)}%</output>
      `;
      slidersEl.appendChild(row);
    });

    slidersEl.querySelectorAll('input[type="range"]').forEach(inp => {
      inp.addEventListener("input", () => {
        weights[Number(inp.dataset.idx)] = Number(inp.value);
        updateMetrics();
      });
    });

    renderSafetyCard(target);
    updateMetrics();
  }

  function updateMetrics() {
    const target = ordered.find(d => d.gene === targetSel.value) || ordered[0];
    const beta = Number(betaEl.value);
    betaOut.value = beta.toFixed(1);

    const wSum = weights.reduce((a, b) => a + b, 0);
    const pi = wSum > 0 ? weights.map(w => w / wSum) : weights.map(() => 1 / weights.length);

    slidersEl.querySelectorAll("output").forEach((out, idx) => {
      out.value = `${(pi[idx] * 100).toFixed(0)}%`;
    });

    let domIdx = 0;
    for (let i = 1; i < pi.length; i++) {
      if (pi[i] > pi[domIdx]) domIdx = i;
    }
    const domIso = target.isoforms[domIdx];
    const domScored = scoreIsoform(target, domIso);

    renderMembraneSVG(target, domIso, domScored);

    if (domScored.abstained) {
      summaryEl.innerHTML = `
        <div class="d3-abstain-banner">
          <strong>Explicit Abstention (<code>GPI_ANCHOR_UNMODELED</code>)</strong> — ${target.gene} (${target.topology.uniprot}) is GPI-anchored without a transmembrane helix. Per Lean 4 soundness theorem (M18B-R12), Stage 5B returns <code>None</code> with zero silent zero-fill.
        </div>
      `;
      return;
    }

    let eSurf = 0, dSol = 0, rHidden = 0;
    target.isoforms.forEach((iso, idx) => {
      const sc = scoreIsoform(target, iso);
      eSurf += pi[idx] * sc.eSurf;
      dSol += pi[idx] * sc.dSol;
      rHidden += pi[idx] * sc.rHidden;
    });
    const aEff = eSurf / (1.0 + beta * dSol);

    summaryEl.innerHTML = `
      <div class="d3-mass-bar" aria-label="Mass conservation bar: E_surf, D_sol, R_hidden">
        <div class="d3-mass-seg esurf" style="width:${(eSurf * 100).toFixed(1)}%" title="E_surf"></div>
        <div class="d3-mass-seg dsol" style="width:${(dSol * 100).toFixed(1)}%" title="D_sol"></div>
        <div class="d3-mass-seg rhidden" style="width:${(rHidden * 100).toFixed(1)}%" title="R_hidden"></div>
      </div>
      <div class="d3-readout-grid">
        <div class="d3-stat">E_surf (EC)<strong>${eSurf.toFixed(3)}</strong></div>
        <div class="d3-stat">D_sol (Decoy)<strong>${dSol.toFixed(3)}</strong></div>
        <div class="d3-stat">R_hidden (IC)<strong>${rHidden.toFixed(3)}</strong></div>
        <div class="d3-stat">A_eff (β=${beta.toFixed(1)})<strong style="color:var(--accent)">${aEff.toFixed(3)}</strong></div>
      </div>
      <p class="card-subtitle" style="margin:.55rem 0 0;font-size:.78rem">
        Exact mass sum: <code>${(eSurf + dSol + rHidden).toFixed(6)}</code> · UniProt <code>${target.topology.uniprot}</code> · Epitope <code>${target.epitope.label}</code> (${target.epitope.start_1based}–${target.epitope.end_1based} aa) · PMID ${target.pmid}
      </p>
    `;
  }

  targetSel.addEventListener("change", updateTarget);
  betaEl.addEventListener("input", updateMetrics);
  updateTarget();
})();
