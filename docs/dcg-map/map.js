"use strict";

async function init() {
  const byId = (id) => document.getElementById(id);
  const map = byId("map");
  const [data, drawing] = await Promise.all(["case.json", "case.svg"].map(async (file) => {
    const response = await fetch(file);
    if (!response.ok) throw new Error(file);
    return file.endsWith(".json") ? response.json() : response.text();
  }));
  const drawingDoc = new DOMParser().parseFromString(drawing, "image/svg+xml");
  const svg = document.importNode(drawingDoc.documentElement, true);
  if (svg.localName !== "svg") throw new Error("Expected SVG");
  const full = svg.getAttribute("viewBox").split(/\s+/).map(Number);
  const nodes = new Map(data.nodes.map((item) => [item.id, item]));
  const shapes = new Map(Array.from(svg.querySelectorAll("g.node"), (shape) => [shape.id.slice(5), shape]));
  const edges = Array.from(svg.querySelectorAll("g.edge"), (shape) => {
    const ends = shape.querySelector("title").textContent.split("->");
    return {shape, ends};
  });
  const point = svg.createSVGPoint();
  let view = full.slice();
  let selected = null;
  let moved = false;
  const pointers = new Map();

  svg.removeAttribute("width");
  svg.removeAttribute("height");
  map.replaceChildren(svg);
  for (const button of ["in", "out", "fit", "left", "up", "down", "right"]) byId(button).disabled = false;
  for (const year of [...new Set(data.nodes.map((item) => item.year).filter(Boolean))].sort()) {
    byId("year").add(new Option(year, year));
  }
  // The source link is also in the item panel, with a keyboard-accessible match list.
  for (const link of svg.querySelectorAll("a")) link.setAttribute("tabindex", "-1");

  function setView(next) {
    view = next;
    svg.setAttribute("viewBox", next.join(" "));
  }

  function mapPoint(x, y) {
    point.x = x;
    point.y = y;
    return point.matrixTransform(svg.getScreenCTM().inverse());
  }

  function zoom(factor, center) {
    const [x, y, width, height] = view;
    const nextWidth = Math.max(32, Math.min(full[2] * 3, width * factor));
    factor = nextWidth / width;
    const c = center ?? {x: x + width / 2, y: y + height / 2};
    setView([c.x + (x - c.x) * factor, c.y + (y - c.y) * factor, nextWidth, height * factor]);
  }

  function bounds(shape) {
    const box = shape.getBBox();
    const matrix = svg.getScreenCTM().inverse().multiply(shape.getScreenCTM());
    const transform = (x, y) => {
      point.x = x;
      point.y = y;
      return point.matrixTransform(matrix);
    };
    return [transform(box.x, box.y), transform(box.x + box.width, box.y + box.height)];
  }

  function fit(ids, pad = 24) {
    const points = ids.flatMap((id) => bounds(shapes.get(id)));
    if (!points.length) return setView(full.slice());
    const xs = points.map((p) => p.x);
    const ys = points.map((p) => p.y);
    setView([Math.min(...xs) - pad, Math.min(...ys) - pad,
      Math.max(...xs) - Math.min(...xs) + 2 * pad, Math.max(...ys) - Math.min(...ys) + 2 * pad]);
  }

  function append(parent, tag, text) {
    const element = document.createElement(tag);
    element.textContent = text;
    parent.append(element);
    return element;
  }

  function show(id, center = true) {
    const node = nodes.get(id);
    if (!node) return;
    if (selected) shapes.get(selected).classList.remove("selected");
    selected = id;
    shapes.get(id).classList.add("selected");
    if (center) fit([id], 44);
    const detail = byId("detail");
    detail.replaceChildren();
    append(detail, "h2", `${id.replace(/^practice-/, "")} · ${node.label}`);
    const laneTitle = {public: "Public record", practice: "Fictional practice", roles: "Role or partner", workflow: "Workflow step"};
    append(detail, "p", [laneTitle[node.lane], node.status, node.year].filter(Boolean).join(" · "));
    if (node.detail) append(detail, "p", node.detail);
    append(detail, "a", "Open source record").href = node.url;
    if (node.record !== node.url) append(append(detail, "p", ""), "a", "Open case summary").href = node.record;
    const related = data.edges.filter((edge) => edge.start === id || edge.end === id);
    if (!related.length) return;
    append(detail, "h3", "What connects to this item");
    const list = append(detail, "ul", "");
    for (const edge of related) {
      const incoming = edge.end === id;
      const other = nodes.get(incoming ? edge.start : edge.end);
      const line = append(list, "li", incoming ? "From · " : "To · ");
      const button = append(line, "button", `${other.id.replace(/^practice-/, "")} · ${other.label}`);
      append(line, "span", ` · ${edge.label}`);
      if (shapes.get(other.id).classList.contains("excluded")) {
        append(line, "span", " · Outside this view. Select to show it.");
      }
      for (const resource of edge.resources ?? []) {
        append(line, "span", " · ");
        append(line, "a", resource.label).href = resource.url;
      }
      button.addEventListener("click", () => {
        if (shapes.get(other.id).classList.contains("excluded")) {
          byId("lane").value = "";
          byId("year").value = "";
        }
        byId("search").value = "";
        update();
        byId("matches").value = other.id;
        show(other.id);
      });
    }
  }

  let visible = [];
  function update() {
    const lane = byId("lane").value;
    const year = byId("year").value;
    const search = byId("search").value.trim().toLowerCase();
    visible = data.nodes.filter((n) => (!lane || n.lane === lane || (lane !== "workflow" && n.lane === "roles")) &&
      (!year || !n.year || n.year === year));
    const active = new Set(visible.map((n) => n.id));
    for (const [id, shape] of shapes) shape.classList.toggle("excluded", !active.has(id));
    for (const {shape, ends} of edges) shape.classList.toggle("excluded", !ends.every((id) => active.has(id)));
    const matches = visible.filter((n) => `${n.id} ${n.label} ${n.detail} ${n.status}`.toLowerCase().includes(search));
    const exactId = (n) => n.id.replace(/^practice-/, "").toLowerCase() === search;
    matches.sort((a, b) => Number(exactId(b)) - Number(exactId(a)));
    byId("matches").replaceChildren(...matches.map((n) =>
      new Option(`${n.id.replace(/^practice-/, "")} · ${n.label}${n.lane === "practice" ? " (fictional)" : ""}`, n.id)));
    byId("matches").selectedIndex = -1;
    byId("count").textContent = `${matches.length} ${matches.length === 1 ? "item" : "items"}`;
  }

  byId("search").addEventListener("input", update);
  byId("search").addEventListener("keydown", (event) => {
    if (event.key === "Enter" && byId("matches").options.length) {
      byId("matches").selectedIndex = 0;
      show(byId("matches").value);
    }
  });
  byId("matches").addEventListener("change", () => show(byId("matches").value));
  for (const select of ["lane", "year"]) byId(select).addEventListener("change", () => {
    update();
    if (selected) show(selected, false);
    fit(visible.map((n) => n.id));
  });
  byId("in").addEventListener("click", () => zoom(.75));
  byId("out").addEventListener("click", () => zoom(1 / .75));
  function reset() {
    byId("lane").value = "";
    byId("year").value = "";
    byId("search").value = "";
    update();
    setView(full.slice());
  }
  byId("fit").addEventListener("click", reset);
  map.addEventListener("wheel", (event) => {
    event.preventDefault();
    zoom(event.deltaY < 0 ? .88 : 1 / .88, mapPoint(event.clientX, event.clientY));
  }, {passive: false});
  function pan(dx, dy) {
    setView([view[0] + view[2] * .2 * dx, view[1] + view[3] * .2 * dy, ...view.slice(2)]);
  }
  for (const [id, offset] of Object.entries({left: [-1, 0], right: [1, 0], up: [0, -1], down: [0, 1]})) {
    byId(id).addEventListener("click", () => pan(...offset));
  }
  map.addEventListener("keydown", (event) => {
    const offsets = {ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1]};
    if (event.key in offsets) {
      pan(...offsets[event.key]);
    } else if (event.key === "+" || event.key === "=") zoom(.75);
    else if (event.key === "-") zoom(1 / .75);
    else if (event.key === "Home") reset();
    else return;
    event.preventDefault();
  });

  map.addEventListener("pointerdown", (event) => {
    if (event.button !== 0) return;
    if (!pointers.size) moved = false;
    pointers.set(event.pointerId, {x: event.clientX, y: event.clientY, target: event.target});
    event.target.setPointerCapture(event.pointerId);
  });
  map.addEventListener("pointermove", (event) => {
    if (!pointers.has(event.pointerId)) return;
    const old = [...pointers.values()];
    const prior = pointers.get(event.pointerId);
    const next = {...prior, x: event.clientX, y: event.clientY};
    if (!moved && Math.hypot(next.x - prior.x, next.y - prior.y) < 4 && pointers.size === 1) return;
    moved = true;
    pointers.set(event.pointerId, next);
    const newPoints = [...pointers.values()];
    const middle = ([a, b = a]) => [(a.x + b.x) / 2, (a.y + b.y) / 2];
    const a = mapPoint(...middle(old));
    const b = mapPoint(...middle(newPoints));
    setView([view[0] + a.x - b.x, view[1] + a.y - b.y, ...view.slice(2)]);
    if (old.length === 2) {
      const distance = ([p, q]) => Math.hypot(p.x - q.x, p.y - q.y);
      if (distance(old) > 0 && distance(newPoints) > 0) zoom(distance(old) / distance(newPoints), a);
    }
  });
  map.addEventListener("pointerup", (event) => {
    const prior = pointers.get(event.pointerId);
    if (prior && !moved && pointers.size === 1) {
      const shape = prior.target.closest(".node");
      if (shape && !shape.classList.contains("excluded")) {
        byId("matches").value = shape.id.slice(5);
        show(shape.id.slice(5), false);
      }
    }
    pointers.delete(event.pointerId);
  });
  map.addEventListener("pointercancel", (event) => pointers.delete(event.pointerId));
  svg.addEventListener("click", (event) => event.preventDefault());
  update();
}

init().catch(() => {
  const map = document.getElementById("map");
  const link = document.createElement("a");
  link.href = "text-index.html";
  link.textContent = "Open the text index";
  map.replaceChildren("The graph could not load. ", link);
});
