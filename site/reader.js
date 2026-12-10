"use strict";
(() => {
  const inventory = window.contributionInventory;
  const host = document.getElementById("scientists");
  if (!inventory || !Array.isArray(inventory.scientists)) {
    host.textContent = "The local contribution inventory could not be loaded.";
    return;
  }
  const normalize = value => value.toLocaleLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const subjects = inventory.scientists;
  const labels = { quantum_core: "Core quantum scientist", relativity_support: "Supporting relativity", classical_prologue_brief: "Brief classical prologue" };
  const briefContext = {
    galileo: "Brief context: classical motion, relativity of uniform motion, and experimental reasoning inherited by twentieth-century physics.",
    kepler: "Brief context: planetary regularities as an example of the relationship between observation and dynamical explanation.",
    huygens: "Brief context: classical waves and mechanics inherited by later radiation theory.",
    hooke: "Brief context: classical physical models, scientific exchange, and the priority history mentioned in the interview.",
    wren: "Brief context: the scientific discussions and publication setting of the classical mechanics prologue.",
    newton: "Brief context: the classical mechanics, gravitation, and mathematical tradition that quantum theory inherited and revised.",
    halley: "Brief context: astronomical inference, scientific collaboration, and the publication of classical mechanics."
  };
  const cards = subjects.map(subject => {
    const card = document.createElement("details");
    card.className = "person";
    card.id = "scientist-" + subject.id;
    card.dataset.group = subject.coverage_role;
    const summary = document.createElement("summary");
    summary.append(document.createTextNode(subject.name));
    const subtitle = document.createElement("small");
    subtitle.textContent = labels[subject.coverage_role];
    summary.append(subtitle);
    card.append(summary);
    const list = document.createElement("ul");
    const displayedTopics = subject.coverage_role === "classical_prologue_brief" ? [] : subject.topics.filter(topic => topic.scope_disposition !== "outside_current_focus_retained_for_provenance");
    for (const topic of displayedTopics) {
      const item = document.createElement("li");
      item.id = topic.id;
      item.textContent = topic.candidate_title;
      list.append(item);
    }
    card.append(list);
    if (briefContext[subject.id]) {
      const context = document.createElement("p");
      context.textContent = briefContext[subject.id];
      card.append(context);
    }
    const audit = document.createElement("p");
    audit.className = "audit";
    audit.textContent = subject.coverage_role === "classical_prologue_brief" ? "Brief sourced background; no full-career technical treatment planned." : "Research seeds within the quantum-focused scope. Source audit and derivations remain pending.";
    card.append(audit);
    if (subject.chapter_destinations && subject.chapter_destinations.length) {
      const chapters = document.createElement("p");
      chapters.className = "audit";
      chapters.append(document.createTextNode("Chapter destinations: "));
      for (const id of subject.chapter_destinations) {
        const link = document.createElement("a");
        link.href = "plan.html#" + id;
        link.textContent = id;
        chapters.append(link, document.createTextNode(" "));
      }
      if (subject.id === "planck") {
        const read = document.createElement("a");
        read.href = "chapters/ch01.html";
        read.textContent = "Read Chapter 1";
        chapters.append(document.createTextNode(" · "), read);
      }
      card.append(chapters);
    }
    host.append(card);
    return { card, text: normalize(subject.name + " " + displayedTopics.map(topic => topic.candidate_title).join(" ") + " " + (briefContext[subject.id] || "")), group: subject.coverage_role };
  });
  let activeGroup = "quantum_core";
  const search = document.getElementById("search");
  const update = () => {
    const query = normalize(search.value);
    let count = 0;
    for (const entry of cards) {
      const visible = (activeGroup === "all" || entry.group === activeGroup) && entry.text.includes(query);
      entry.card.hidden = !visible;
      if (visible) count++;
    }
    document.getElementById("count").textContent = `${count} scientists shown`;
    document.getElementById("empty").hidden = count !== 0;
  };
  search.addEventListener("input", update);
  const buttons = [...document.querySelectorAll("[data-group]")].filter(element => element.tagName === "BUTTON");
  for (const button of buttons) button.addEventListener("click", () => {
    activeGroup = button.dataset.group;
    for (const other of buttons) other.setAttribute("aria-pressed", String(other === button));
    update();
  });
  document.getElementById("expand").addEventListener("click", event => {
    const visible = cards.filter(entry => !entry.card.hidden);
    const open = visible.some(entry => !entry.card.open);
    for (const entry of visible) entry.card.open = open;
    event.currentTarget.textContent = open ? "Collapse visible entries" : "Expand visible entries";
  });
  window.addEventListener("beforeprint", () => { for (const entry of cards) { entry.wasOpen = entry.card.open; entry.wasHidden = entry.card.hidden; entry.card.open = true; entry.card.hidden = false; } });
  window.addEventListener("afterprint", () => { for (const entry of cards) { entry.card.open = entry.wasOpen; entry.card.hidden = entry.wasHidden; } });
  const openHash = () => {
    if (!location.hash) return;
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    const card = target && target.closest(".person");
    if (card) { card.open = true; card.hidden = false; target.scrollIntoView(); }
  };
  window.addEventListener("hashchange", openHash);
  update();
  openHash();
})();
