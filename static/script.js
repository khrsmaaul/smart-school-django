document.addEventListener("DOMContentLoaded", () => {

    /* =======================
       1. PROGRAM SECTION
       ======================= */
    const programObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add("show");
            } else {
                entry.target.classList.remove("show");
            }
        });
    }, { threshold: 0.1 });

    // badge, title, item, image
    document.querySelectorAll(".program-badge, .program-title, .program-item, .program-image")
        .forEach(el => programObserver.observe(el));

    // animasi delay tiap item
    const items = document.querySelectorAll(".program-item");
    items.forEach((item, i) => {
        programObserver.observe(item);
        item.style.transitionDelay = `${i * 0.2}s`;
    });


    /* =======================
       2. STATISTIK SECTION
       ======================= */
    const statsObserver = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const el = entry.target.querySelector(".statistik-value");
                startCounter(el);
                entry.target.classList.add("show");
                statsObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.5 });

    document.querySelectorAll(".statistik-item").forEach(item => {
        statsObserver.observe(item);
    });

    // Fungsi counter
    function startCounter(el) {
        const text = el.textContent.trim();
        const numberMatch = text.match(/\d+/);
        const suffix = text.replace(/\d+/g, "");
        const target = numberMatch ? parseInt(numberMatch[0]) : 0;
        let current = 0;
        const duration = 2500;
        const stepTime = 20;
        const increment = target / (duration / stepTime);

        el.textContent = "0" + suffix;

        const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
                el.textContent = target + suffix;
                clearInterval(timer);
            } else {
                el.textContent = Math.floor(current) + suffix;
            }
        }, stepTime);
    }


    /* =======================
       3. KONTAK SECTION
       ======================= */
    const map = document.querySelector(".map-container");
    const nama = document.querySelector(".kontak-input.nama");
    const telp = document.querySelector(".kontak-input.telp");
    const pesan = document.querySelector(".kontak-input.pesan");
    const button = document.querySelector(".button-submit");

    const kontakObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                map.classList.add("slideRight");
                setTimeout(() => button.classList.add("slideUp"), 200);
                setTimeout(() => pesan.classList.add("slideUp"), 400);
                setTimeout(() => telp.classList.add("slideUp"), 600);
                setTimeout(() => nama.classList.add("slideUp"), 800);
            } else {
                map.classList.remove("slideRight");
                [nama, telp, pesan, button].forEach(el => el.classList.remove("slideUp"));
            }
        });
    }, { threshold: 0.2 });

    kontakObserver.observe(document.querySelector("#kontak"));

});
/* =======================
   NAVIGASI SCROLLSPY
   ======================= */
const sections = document.querySelectorAll("section[id]");
const navLinks = document.querySelectorAll(".nav-item a");

const navObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        navLinks.forEach((link) => {
          link.classList.remove("active");
          if (link.getAttribute("href").substring(1) === entry.target.id) {
            link.classList.add("active");
          }
        });
      }
    });
  },
  {
    threshold: 0.6, // 60% section kelihatan baru dianggap aktif
  }
);

sections.forEach((section) => navObserver.observe(section));

/* =======================
   SIDEBAR MENU
   ======================= */
const hamburger = document.querySelector(".hamburger");
const sidebar = document.querySelector(".sidebar");

hamburger.addEventListener("click", () => {
  hamburger.classList.toggle("active");
  sidebar.classList.toggle("active");
});

// auto close sidebar kalau klik link
document.querySelectorAll(".sidebar a").forEach(link => {
  link.addEventListener("click", () => {
    hamburger.classList.remove("active");
    sidebar.classList.remove("active");
  });
});
