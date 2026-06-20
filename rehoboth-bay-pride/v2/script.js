/* Rehoboth Bay Pride 2026 — v2 */
(function () {
  "use strict";

  /* ---------- Mobile nav ---------- */
  const toggle = document.querySelector(".nav__toggle");
  const menu = document.getElementById("navmenu");
  if (toggle && menu) {
    toggle.addEventListener("click", () => {
      const open = menu.classList.toggle("open");
      toggle.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", String(open));
    });
    menu.querySelectorAll("a").forEach((a) =>
      a.addEventListener("click", () => {
        menu.classList.remove("open");
        toggle.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      })
    );
  }

  /* ---------- Countdown ---------- */
  const target = new Date("August 30, 2026 11:00:00").getTime();
  const end = new Date("August 30, 2026 16:00:00").getTime();
  const el = document.getElementById("countdown");

  const unit = (n, l) =>
    `<div class="count-unit"><span class="count-num">${n}</span><span class="count-lbl">${l}</span></div>`;

  function tick() {
    if (!el) return;
    const now = Date.now();
    const d = target - now;
    if (d > 0) {
      const days = Math.floor(d / 864e5);
      const hrs = Math.floor((d % 864e5) / 36e5);
      const min = Math.floor((d % 36e5) / 6e4);
      const sec = Math.floor((d % 6e4) / 1e3);
      el.innerHTML = unit(days, "Days") + unit(hrs, "Hrs") + unit(min, "Min") + unit(sec, "Sec");
    } else if (now <= end) {
      el.innerHTML = '<span class="countdown--done">🌈 It\'s Pride day on the bay! 🛟</span>';
    } else {
      el.innerHTML = '<span class="countdown--done">See you next year! 🌈</span>';
    }
  }
  tick();
  setInterval(tick, 1000);

  /* ---------- Gallery lightbox ---------- */
  const lightbox = document.getElementById("lightbox");
  const lightboxImg = document.getElementById("lightboxImg");
  const closeBtn = lightbox && lightbox.querySelector(".lightbox__close");

  function openLightbox(src, alt) {
    if (!lightbox) return;
    lightboxImg.src = src;
    lightboxImg.alt = alt || "";
    lightbox.hidden = false;
    document.body.style.overflow = "hidden";
  }
  function closeLightbox() {
    if (!lightbox) return;
    lightbox.hidden = true;
    lightboxImg.src = "";
    document.body.style.overflow = "";
  }
  document.querySelectorAll(".shot").forEach((btn) =>
    btn.addEventListener("click", () => {
      const img = btn.querySelector("img");
      if (img) openLightbox(img.src, img.alt);
    })
  );
  if (lightbox) {
    closeBtn.addEventListener("click", closeLightbox);
    lightbox.addEventListener("click", (e) => { if (e.target === lightbox) closeLightbox(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeLightbox(); });
  }

  /* ---------- Newsletter ---------- */
  const form = document.getElementById("signup");
  const note = document.getElementById("signupNote");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = form.querySelector("input[type=email]").value;
      if (note) note.textContent = `🎉 You're on the list, ${email.split("@")[0]}! Watch your inbox.`;
      form.reset();
    });
  }

  /* ---------- Add to cart (demo) ---------- */
  document.querySelectorAll(".add-cart").forEach((btn) =>
    btn.addEventListener("click", () => {
      const original = btn.textContent;
      btn.textContent = "Added! ✓";
      btn.style.background = "var(--teal)";
      btn.style.color = "#fff";
      setTimeout(() => {
        btn.textContent = original;
        btn.style.background = "";
        btn.style.color = "";
      }, 1600);
    })
  );
})();

/* ---------- Apple Wallet ---------- */
function addToWallet() {
  const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
  if (isIOS) {
    window.location.href = "/passes/rehoboth-pride-2026.pkpass";
  } else {
    alert("Apple Wallet passes open on iPhone, iPad, or Apple Watch. Visit this page on your iOS device to add your Rehoboth Bay Pride 2026 pass.");
  }
}
