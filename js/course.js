function buildToc() {
  const box = document.querySelector(".toc");
  if (!box) return;
  const heads = document.querySelectorAll(".content h2:not(.no-toc)");
  if (heads.length < 2) { box.remove(); return; }
  const ul = document.createElement("ul");
  heads.forEach((h, i) => {
    if (!h.id) h.id = "s" + i + "-" + h.textContent.toLowerCase().replace(/[^a-z0-9]+/g, "-").slice(0, 40);
    const li = document.createElement("li");
    const a = document.createElement("a");
    a.href = "#" + h.id;
    a.textContent = h.textContent;
    li.appendChild(a);
    ul.appendChild(li);
  });
  box.appendChild(ul);
  spy(heads, ul);
}

function spy(heads, ul) {
  const links = ul.querySelectorAll("a");
  const mark = (id) => links.forEach(a => a.classList.toggle("active", a.hash === "#" + id));
  const obs = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) mark(e.target.id); });
  }, { rootMargin: "0px 0px -75% 0px" });
  heads.forEach(h => obs.observe(h));
}

function copyButtons() {
  document.querySelectorAll("pre").forEach(pre => {
    const btn = document.createElement("button");
    btn.className = "copy-btn";
    btn.textContent = "copy";
    btn.addEventListener("click", () => {
      navigator.clipboard.writeText(pre.querySelector("code")?.innerText ?? pre.innerText);
      btn.textContent = "copied";
      setTimeout(() => (btn.textContent = "copy"), 1500);
    });
    pre.style.position = "relative";
    btn.style.cssText = "position:absolute;top:0.5rem;right:0.5rem;font:600 0.65rem/1 'Bricolage Grotesque',sans-serif;letter-spacing:0.08em;text-transform:uppercase;background:rgba(255,255,255,0.08);color:#8fa3b5;border:1px solid rgba(255,255,255,0.15);border-radius:5px;padding:0.3rem 0.5rem;cursor:pointer";
    pre.appendChild(btn);
  });
}

function mobileMenu() {
  const btn = document.querySelector(".menu-btn");
  const sidebar = document.querySelector(".sidebar");
  if (!btn || !sidebar) return;
  btn.addEventListener("click", () => sidebar.classList.toggle("open"));
  document.addEventListener("click", e => {
    if (sidebar.classList.contains("open") && !sidebar.contains(e.target) && e.target !== btn) {
      sidebar.classList.remove("open");
    }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  buildToc();
  copyButtons();
  mobileMenu();
  document.querySelector(".sidebar a.current")?.scrollIntoView({ block: "center" });
});
