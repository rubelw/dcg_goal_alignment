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

  function filter() {
    let count = 0;
    const active = meetingSelect.value || personSelect.value || topicSelect.value;
    for (const group of meetings.values()) {
      let visible = false;
      for (const item of group.questions) {
        const matches = (!meetingSelect.value || meetingSelect.value === group.id)
          && (!personSelect.value || personSelect.value === item.person)
          && (!topicSelect.value || topicSelect.value === item.topic);
        for (const element of item.elements) element.hidden = !matches;
        visible ||= matches;
        if (matches) count++;
      }
      for (const element of group.intro) element.hidden = Boolean(active && !visible);
    }
    status.textContent = count
      ? `Showing ${count} of ${questions.length} questions.`
      : "No questions match these filters. Change a filter or clear all filters.";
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
  filter();
})();
