// ---- Terminal typing effect ----------------------------------------
document.addEventListener("DOMContentLoaded", () => {
  const body = document.querySelector(".terminal-body");
  if (body) {
    const lines = Array.from(body.querySelectorAll(".line"));
    let i = 0;
    function typeLine() {
      if (i >= lines.length) return;
      const el = lines[i];
      const text = el.dataset.text || "";
      el.style.opacity = 1;
      el.textContent = "";
      let c = 0;
      const speed = 18;
      const interval = setInterval(() => {
        el.textContent = text.slice(0, c + 1);
        c++;
        if (c >= text.length) {
          clearInterval(interval);
          i++;
          setTimeout(typeLine, 260);
        }
      }, speed);
    }
    typeLine();
  }

  // ---- Scroll reveal --------------------------------------------------
  const revealEls = document.querySelectorAll(".reveal");
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );
  revealEls.forEach((el) => io.observe(el));
});
