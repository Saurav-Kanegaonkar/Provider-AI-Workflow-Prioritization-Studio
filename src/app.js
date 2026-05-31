const money = new Intl.NumberFormat("en-US");

async function loadPayload() {
  const response = await fetch("analysis/outputs/app_payload.json");
  if (!response.ok) {
    throw new Error("Unable to load app payload");
  }
  return response.json();
}

function byId(id) {
  return document.getElementById(id);
}

function metric(label, value, helper) {
  return `
    <article class="metric">
      <span>${label}</span>
      <strong>${value}</strong>
      <small>${helper}</small>
    </article>
  `;
}

function renderSummary(payload) {
  const top = payload.workflows[0];
  byId("summaryPanel").innerHTML = [
    metric("Top workflow", top.workflow_name, "Highest weighted product score"),
    metric("Priority score", top.priority_score, "Access, burden, quality, AI fit, readiness"),
    metric("Evidence records", money.format(payload.summary.evidence_records), "Synthetic discovery signals"),
    metric("Build-now candidates", payload.summary.build_now_count, "Ready for pilot shaping"),
  ].join("");
}

function renderWorkflowTable(workflows) {
  const rows = workflows.map((row) => `
    <tr>
      <td>
        <strong>${row.workflow_name}</strong>
        <small>${row.domain} | ${row.primary_persona}</small>
      </td>
      <td>${row.member_access_impact}</td>
      <td>${row.provider_burden}</td>
      <td>${row.quality_gap}</td>
      <td>${row.ai_fit}</td>
      <td>${row.data_readiness}</td>
      <td><span class="decision ${row.decision.toLowerCase().replaceAll(" ", "-")}">${row.decision}</span></td>
      <td><strong>${row.priority_score}</strong></td>
    </tr>
  `).join("");

  byId("workflowTable").innerHTML = `
    <table>
      <thead>
        <tr>
          <th>Workflow</th>
          <th>Access</th>
          <th>Burden</th>
          <th>Quality</th>
          <th>AI fit</th>
          <th>Readiness</th>
          <th>Decision</th>
          <th>Score</th>
        </tr>
      </thead>
      <tbody>${rows}</tbody>
    </table>
  `;
}

function renderTopWorkflow(workflows) {
  const top = workflows[0];
  byId("topWorkflow").innerHTML = `
    <div class="top-card">
      <p class="eyebrow">${top.domain}</p>
      <h3>${top.workflow_name}</h3>
      <p>${top.problem}</p>
      <dl>
        <div><dt>Primary persona</dt><dd>${top.primary_persona}</dd></div>
        <div><dt>Risk score</dt><dd>${top.regulatory_risk}</dd></div>
        <div><dt>Effort score</dt><dd>${top.delivery_effort}</dd></div>
      </dl>
      <div class="recommendation">${top.recommendation}</div>
    </div>
  `;
}

function renderEvidence(payload) {
  const topId = payload.workflows[0].workflow_id;
  const signals = payload.evidence.filter((row) => row.workflow_id === topId);
  const max = Math.max(...signals.map((row) => row.signal_volume));
  byId("evidenceBars").innerHTML = signals.map((row) => `
    <div class="bar-row">
      <div>
        <strong>${row.signal_type}</strong>
        <small>${row.insight}</small>
      </div>
      <div class="bar-track"><span style="width:${(row.signal_volume / max) * 100}%"></span></div>
      <b>${row.signal_volume}</b>
    </div>
  `).join("");
}

function renderStories(stories) {
  byId("storyCards").innerHTML = stories.map((story) => `
    <article class="story-card">
      <div class="story-top">
        <span>${story.story_id}</span>
        <b>${story.priority}</b>
      </div>
      <h3>${story.epic}</h3>
      <p>${story.story}</p>
      <section>
        <h4>Acceptance criteria</h4>
        <p>${story.acceptance}</p>
      </section>
      <section>
        <h4>Test case</h4>
        <p>${story.test_case}</p>
      </section>
      <footer>${story.dependency}</footer>
    </article>
  `).join("");
}

function renderRelease(releases) {
  byId("releaseTimeline").innerHTML = releases.map((release) => `
    <article class="timeline-item">
      <div class="timeline-marker"></div>
      <div>
        <div class="story-top">
          <span>${release.weeks}</span>
          <b>${release.status}</b>
        </div>
        <h3>${release.phase}</h3>
        <p>${release.goal}</p>
        <small>${release.exit_criteria}</small>
        <footer>${release.owner}</footer>
      </div>
    </article>
  `).join("");
}

function renderQuality(checks) {
  byId("qualityChecks").innerHTML = checks.map((check) => `
    <article class="quality-card ${check.status.toLowerCase()}">
      <div>
        <strong>${check.check_name}</strong>
        <span>${check.source}</span>
      </div>
      <b>${check.pass_rate}%</b>
      <p>${check.decision_use}</p>
    </article>
  `).join("");
}

function bindTabs() {
  document.querySelectorAll(".tab-button").forEach((button) => {
    button.addEventListener("click", () => {
      document.querySelectorAll(".tab-button").forEach((tab) => tab.classList.remove("active"));
      document.querySelectorAll(".surface").forEach((surface) => surface.classList.remove("active"));
      button.classList.add("active");
      byId(button.dataset.view).classList.add("active");
    });
  });
}

loadPayload().then((payload) => {
  renderSummary(payload);
  renderWorkflowTable(payload.workflows);
  renderTopWorkflow(payload.workflows);
  renderEvidence(payload);
  renderStories(payload.stories);
  renderRelease(payload.releases);
  renderQuality(payload.qualityChecks);
  bindTabs();
}).catch((error) => {
  document.body.innerHTML = `<main class="shell"><div class="panel"><h1>Payload error</h1><p>${error.message}</p></div></main>`;
});
