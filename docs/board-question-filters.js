(() => {
  const form = document.querySelector("#board-question-filters");
  if (!form) return;

  const meetings = new Map();
  let meeting;
  let question;

  for (const element of form.closest("main").children) {
    if (element.tagName === "H2") {
      if (element.id === "review-coverage") break;
      meeting = { id: element.id, title: element.textContent, intro: [element], questions: [] };
      meetings.set(meeting.id, meeting);
      question = null;
    } else if (meeting && element.tagName === "H3") {
      question = { elements: [element] };
      meeting.questions.push(question);
    } else if (question) {
      question.elements.push(element);
      const label = element.querySelector("strong")?.textContent;
      if (!question.person && label) {
        question.person = label.replace(/\s+\([^()]+\)$/, "");
      }
      const topic = element.querySelector(".board-question-topic");
      if (topic) question.topic = topic.textContent.replace(/^Topic · /, "");
    } else if (meeting) {
      meeting.intro.push(element);
    }
  }

  const meetingSelect = form.elements.meeting;
  const personSelect = form.elements.person;
  const topicSelect = form.elements.topic;
  const status = document.querySelector("#board-question-results");
  const chart = document.querySelector("#board-question-chart");
  const chartSummary = document.querySelector("#board-question-chart-summary");
  const chartTopics = document.querySelector("#board-question-chart-topics");
  const questions = [...meetings.values()].flatMap(group => group.questions);
  if (!questions.length || questions.some(item => !item.person || !item.topic)) return;

  for (const group of meetings.values()) {
    if (group.questions.length) {
      meetingSelect.add(new Option(group.title, group.id));
    }
  }
  for (const [select, field] of [[personSelect, "person"], [topicSelect, "topic"]]) {
    const values = [...new Set(questions.map(item => item[field]))].sort((a, b) => a.localeCompare(b));
    for (const value of values) select.add(new Option(value, value));
  }

  function renderChart(counts, total) {
    const person = personSelect.value || "Board-wide";
    const meeting = meetings.get(meetingSelect.value)?.title || "all reviewed meetings";
    chartSummary.textContent = total
      ? `${person} · ${meeting} · ${total} ${total === 1 ? "question" : "questions"}`
      : `${person} · ${meeting} · No questions in this selection.`;

    const ranked = [...counts].sort(([topicA, countA], [topicB, countB]) =>
      countB - countA || topicA.localeCompare(topicB));
    const rows = ranked.map(([topic, count]) => {
      const share = count / total;
      const row = document.createElement("li");
      const text = document.createElement("div");
      text.className = "board-question-chart-label";
      const name = document.createElement("span");
      name.textContent = topic;
      const value = document.createElement("strong");
      const percent = (share * 100).toLocaleString("en-US", { maximumFractionDigits: 1 });
      value.textContent = `${count} · ${percent}%`;
      text.append(name, value);
      const track = document.createElement("div");
      track.className = "board-question-chart-track";
      track.setAttribute("aria-hidden", "true");
      const bar = document.createElement("div");
      bar.style.width = `${share * 100}%`;
      track.append(bar);
      row.append(text, track);
      return row;
    });
    chartTopics.replaceChildren(...rows);
  }

  function filter() {
    let count = 0;
    let chartTotal = 0;
    const topicCounts = new Map();
    const active = meetingSelect.value || personSelect.value || topicSelect.value;
    for (const group of meetings.values()) {
      let visible = false;
      for (const item of group.questions) {
        const inChart = (!meetingSelect.value || meetingSelect.value === group.id)
          && (!personSelect.value || personSelect.value === item.person);
        if (inChart) {
          topicCounts.set(item.topic, (topicCounts.get(item.topic) || 0) + 1);
          chartTotal++;
        }
        const matches = inChart && (!topicSelect.value || topicSelect.value === item.topic);
        for (const element of item.elements) element.hidden = !matches;
        visible ||= matches;
        if (matches) count++;
      }
      for (const element of group.intro) element.hidden = Boolean(active && !visible);
    }
    status.textContent = count
      ? `Showing ${count} of ${questions.length} questions.`
      : "No questions match these filters. Change a filter or clear all filters.";
    renderChart(topicCounts, chartTotal);
  }

  form.addEventListener("submit", event => event.preventDefault());
  form.addEventListener("change", filter);
  form.addEventListener("reset", () => requestAnimationFrame(filter));

  // Meeting index links always open the selected meeting, even after filtering.
  form.closest("main").addEventListener("click", event => {
    const link = event.target.closest("a[href^='#']");
    if (!link || !meetings.has(link.hash.slice(1))) return;
    meetingSelect.value = personSelect.value = topicSelect.value = "";
    filter();
  });

  form.hidden = false;
  chart.hidden = false;
  filter();
})();
