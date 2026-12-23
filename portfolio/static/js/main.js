/* ==========================================================================
   DINESHKUMAR R — High-Animation Portfolio Interactions & Flask API Bridge
   ========================================================================== */

(() => {
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------------- Toast Helper ---------------- */
  const toastEl = document.getElementById('toast');
  let toastTimer = null;
  function showToast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2400);
  }

  /* ---------------- Boot Preloader ---------------- */
  const preloader = document.getElementById('preloader');
  const preBar = document.getElementById('preloader-bar');
  const preCount = document.getElementById('preloader-count');
  const preStatus = document.getElementById('preloader-status');

  const bootSteps = [
    'Initializing Flask runtime...',
    'Mounting SQLite telemetry...',
    'Calibrating animations...',
    'System ready.',
  ];

  function finishBoot() {
    document.body.classList.add('loaded');
    if (preloader) {
      preloader.classList.add('done');
      setTimeout(() => preloader.remove(), 950);
    }
  }

  if (prefersReducedMotion || !preloader) {
    finishBoot();
  } else {
    let pct = 0;
    const tick = setInterval(() => {
      pct = Math.min(100, pct + Math.floor(Math.random() * 18) + 9);
      if (preBar) preBar.style.width = `${pct}%`;
      if (preCount) preCount.textContent = `${String(pct).padStart(2, '0')}%`;
      const stepIdx = Math.min(bootSteps.length - 1, Math.floor((pct / 100) * bootSteps.length));
      if (preStatus) preStatus.textContent = bootSteps[stepIdx];
      if (pct >= 100) {
        clearInterval(tick);
        setTimeout(finishBoot, 200);
      }
    }, 65);
  }

  /* ---------------- Interactive Ambient Canvas ---------------- */
  const canvas = document.getElementById('ambient-canvas');
  if (canvas && !prefersReducedMotion) {
    const ctx = canvas.getContext('2d');
    let width = 0;
    let height = 0;
    let particles = [];
    const mouse = { x: -9999, y: -9999 };
    let rafId = null;

    function resize() {
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
      const count = Math.min(58, Math.max(24, Math.floor((width * height) / 26000)));
      particles = Array.from({ length: count }, () => ({
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.35,
        vy: (Math.random() - 0.5) * 0.35,
        r: Math.random() * 1.6 + 0.6,
        lime: Math.random() > 0.68,
      }));
    }

    function draw() {
      ctx.clearRect(0, 0, width, height);

      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];
        const dxm = mouse.x - p.x;
        const dym = mouse.y - p.y;
        const dm = Math.hypot(dxm, dym);
        if (dm < 170 && dm > 1) {
          p.x -= (dxm / dm) * 0.65;
          p.y -= (dym / dm) * 0.65;
        }

        p.x += p.vx;
        p.y += p.vy;
        if (p.x < 0) p.x = width;
        if (p.x > width) p.x = 0;
        if (p.y < 0) p.y = height;
        if (p.y > height) p.y = 0;

        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = p.lime ? 'rgba(200, 255, 62, 0.55)' : 'rgba(140, 147, 164, 0.36)';
        ctx.fill();

        for (let j = i + 1; j < particles.length; j++) {
          const q = particles[j];
          const dist = Math.hypot(p.x - q.x, p.y - q.y);
          if (dist < 130) {
            const alpha = (1 - dist / 130) * 0.14;
            ctx.beginPath();
            ctx.moveTo(p.x, p.y);
            ctx.lineTo(q.x, q.y);
            ctx.strokeStyle = p.lime || q.lime
              ? `rgba(200, 255, 62, ${alpha})`
              : `rgba(140, 147, 164, ${alpha * 0.7})`;
            ctx.lineWidth = 0.8;
            ctx.stroke();
          }
        }
      }

      rafId = requestAnimationFrame(draw);
    }

    resize();
    draw();
    window.addEventListener('resize', resize);
    window.addEventListener('mousemove', (e) => {
      mouse.x = e.clientX;
      mouse.y = e.clientY;
    }, { passive: true });
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) cancelAnimationFrame(rafId);
      else rafId = requestAnimationFrame(draw);
    });
  }

  /* ---------------- Custom Magnetic Cursor ---------------- */
  const hasFinePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const dot = document.getElementById('cursor-dot');
  const ring = document.getElementById('cursor-ring');
  const label = document.getElementById('cursor-label');

  if (hasFinePointer && dot && ring && !prefersReducedMotion) {
    document.body.classList.add('custom-cursor-ready');
    let cx = window.innerWidth / 2;
    let cy = window.innerHeight / 2;
    let rx = cx;
    let ry = cy;

    window.addEventListener('mousemove', (e) => {
      cx = e.clientX;
      cy = e.clientY;
      dot.style.left = `${cx}px`;
      dot.style.top = `${cy}px`;
    }, { passive: true });

    const loopCursor = () => {
      rx += (cx - rx) * 0.18;
      ry += (cy - ry) * 0.18;
      ring.style.left = `${rx}px`;
      ring.style.top = `${ry}px`;
      requestAnimationFrame(loopCursor);
    };
    loopCursor();

    document.addEventListener('mouseover', (e) => {
      const target = e.target.closest('[data-cursor]');
      if (target) {
        if (label) label.textContent = target.dataset.cursor;
        ring.classList.add('active');
      }
    });
    document.addEventListener('mouseout', (e) => {
      const target = e.target.closest('[data-cursor]');
      if (target) ring.classList.remove('active');
    });
  }

  /* ---------------- Magnetic Buttons ---------------- */
  if (hasFinePointer && !prefersReducedMotion) {
    document.querySelectorAll('.magnetic').forEach((el) => {
      el.addEventListener('mousemove', (e) => {
        const rect = el.getBoundingClientRect();
        const x = (e.clientX - rect.left - rect.width / 2) * 0.22;
        const y = (e.clientY - rect.top - rect.height / 2) * 0.22;
        el.style.transform = `translate(${x}px, ${y}px)`;
      });
      el.addEventListener('mouseleave', () => {
        el.style.transform = '';
      });
    });
  }

  /* ---------------- Spotlight & 3D Tilt Cards ---------------- */
  document.querySelectorAll('.spotlight-card').forEach((card) => {
    card.addEventListener('mousemove', (e) => {
      const rect = card.getBoundingClientRect();
      card.style.setProperty('--mx', `${e.clientX - rect.left}px`);
      card.style.setProperty('--my', `${e.clientY - rect.top}px`);
    }, { passive: true });
  });

  if (hasFinePointer && !prefersReducedMotion) {
    document.querySelectorAll('.tilt-card').forEach((card) => {
      const strength = parseFloat(card.dataset.tiltStrength || '7');
      card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        const px = (e.clientX - rect.left) / rect.width - 0.5;
        const py = (e.clientY - rect.top) / rect.height - 0.5;
        card.style.transform = `perspective(900px) rotateY(${px * strength}deg) rotateX(${-py * strength}deg)`;
      });
      card.addEventListener('mouseleave', () => {
        card.style.transform = '';
      });
    });
  }

  /* ---------------- Live IST Clock ---------------- */
  const clockEl = document.getElementById('live-clock');
  if (clockEl) {
    const updateClock = () => {
      try {
        clockEl.textContent = new Intl.DateTimeFormat('en-IN', {
          timeZone: 'Asia/Kolkata',
          hour: '2-digit',
          minute: '2-digit',
          second: '2-digit',
          hour12: false,
        }).format(new Date());
      } catch {
        clockEl.textContent = new Date().toTimeString().slice(0, 8);
      }
    };
    updateClock();
    setInterval(updateClock, 1000);
  }

  /* ---------------- Role Typewriter Rotator ---------------- */
  const rotator = document.getElementById('role-rotator');
  if (rotator && !prefersReducedMotion) {
    let roles = [];
    try { roles = JSON.parse(rotator.dataset.roles || '[]'); } catch { roles = []; }
    if (roles.length > 1) {
      let idx = 0;
      let charIdx = roles[0].length;
      let deleting = false;

      const typeTick = () => {
        const word = roles[idx];
        if (!deleting) {
          charIdx++;
          rotator.textContent = word.slice(0, charIdx);
          if (charIdx === word.length) {
            deleting = true;
            setTimeout(typeTick, 1900);
            return;
          }
          setTimeout(typeTick, 62);
        } else {
          charIdx--;
          rotator.textContent = word.slice(0, charIdx);
          if (charIdx === 0) {
            deleting = false;
            idx = (idx + 1) % roles.length;
            setTimeout(typeTick, 240);
            return;
          }
          setTimeout(typeTick, 36);
        }
      };
      setTimeout(() => { deleting = true; typeTick(); }, 2200);
    }
  }

  /* ---------------- Scroll Progress, Sticky Header & Active Section ---------------- */
  const progressBar = document.getElementById('scroll-progress');
  const header = document.getElementById('site-header');
  const navLinks = document.querySelectorAll('.nav-link');
  const dockDots = document.querySelectorAll('.dock-dot');
  const sections = document.querySelectorAll('main section[id]');

  function onScroll() {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    if (progressBar && docHeight > 0) {
      progressBar.style.width = `${(scrollTop / docHeight) * 100}%`;
    }
    if (header) header.classList.toggle('scrolled', scrollTop > 36);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const spy = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const id = entry.target.id;
          navLinks.forEach((l) => l.classList.toggle('active', l.dataset.section === id));
          dockDots.forEach((d) => d.classList.toggle('active', d.dataset.target === id));
        }
      });
    },
    { rootMargin: '-42% 0px -48% 0px' }
  );
  sections.forEach((s) => spy.observe(s));

  /* ---------------- Mobile Menu ---------------- */
  const menuToggle = document.getElementById('menu-toggle');
  const mobileMenu = document.getElementById('mobile-menu');
  if (menuToggle && mobileMenu) {
    const setMenu = (open) => {
      menuToggle.classList.toggle('open', open);
      mobileMenu.classList.toggle('open', open);
      menuToggle.setAttribute('aria-expanded', String(open));
      mobileMenu.setAttribute('aria-hidden', String(!open));
      document.body.style.overflow = open ? 'hidden' : '';
    };
    menuToggle.addEventListener('click', () => setMenu(!mobileMenu.classList.contains('open')));
    mobileMenu.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
  }

  /* ---------------- Scroll Reveal & Counters ---------------- */
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('in-view');
          // Animate counters inside
          entry.target.querySelectorAll('.counter').forEach((counter) => {
            if (counter.dataset.animated) return;
            counter.dataset.animated = '1';
            const target = parseInt(counter.dataset.target || '0', 10);
            const dur = 1100;
            const start = performance.now();
            const step = (now) => {
              const p = Math.min(1, (now - start) / dur);
              const eased = 1 - Math.pow(1 - p, 3);
              counter.textContent = Math.round(eased * target);
              if (p < 1) requestAnimationFrame(step);
            };
            requestAnimationFrame(step);
          });
          revealObserver.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.14 }
  );

  document.querySelectorAll('.reveal, .timeline').forEach((el) => revealObserver.observe(el));

  /* ---------------- Skill Filter Bar w/ Sliding Pill ---------------- */
  const skillFilterBar = document.getElementById('skill-filters');
  const skillIndicator = document.getElementById('skill-filter-indicator');
  const skillCards = document.querySelectorAll('.skill-card');

  function moveSkillIndicator(btn) {
    if (!skillIndicator || !btn || !skillFilterBar) return;
    const barRect = skillFilterBar.getBoundingClientRect();
    const btnRect = btn.getBoundingClientRect();
    const leftOffset = parseFloat(getComputedStyle(skillIndicator).left) || 0;
    skillIndicator.style.width = `${btnRect.width}px`;
    skillIndicator.style.transform = `translateX(${btnRect.left - barRect.left - leftOffset}px)`;
  }

  if (skillFilterBar) {
    const btns = skillFilterBar.querySelectorAll('.filter-btn');
    const activeInitial = skillFilterBar.querySelector('.filter-btn.active');
    setTimeout(() => moveSkillIndicator(activeInitial), 120);
    window.addEventListener('resize', () => moveSkillIndicator(skillFilterBar.querySelector('.filter-btn.active')));

    btns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const filter = btn.dataset.filter;
        btns.forEach((b) => {
          b.classList.toggle('active', b === btn);
          b.setAttribute('aria-selected', String(b === btn));
        });
        moveSkillIndicator(btn);

        skillCards.forEach((card) => {
          const match = filter === 'all' || card.dataset.category === filter;
          card.classList.toggle('hidden-card', !match);
          if (match) {
            card.classList.add('in-view');
            card.style.animation = 'none';
            void card.offsetWidth;
            card.style.animation = '';
          }
        });
      });
    });
  }

  /* ---------------- Certificate Filter ---------------- */
  const certFilters = document.getElementById('cert-filters');
  if (certFilters) {
    const btns = certFilters.querySelectorAll('.filter-btn');
    const cards = document.querySelectorAll('.cert-card');
    btns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const filter = btn.dataset.certFilter;
        btns.forEach((b) => b.classList.toggle('active', b === btn));
        cards.forEach((c) => {
          const show = filter === 'all' || c.dataset.certCategory === filter;
          c.classList.toggle('hidden-card', !show);
          if (show) c.classList.add('in-view');
        });
      });
    });
  }

  /* ---------------- Live Mockup Animations ---------------- */
  // Akila Traders interactive order flow stepper
  const pipeWrap = document.getElementById('store-pipeline');
  if (pipeWrap) {
    const steps = pipeWrap.querySelectorAll('.pipe-step');
    let activeIdx = 0;
    const setActive = (i) => {
      activeIdx = i;
      steps.forEach((s, idx) => s.classList.toggle('active', idx === activeIdx));
    };
    steps.forEach((s, idx) => s.addEventListener('click', () => setActive(idx)));
    if (!prefersReducedMotion) {
      setInterval(() => setActive((activeIdx + 1) % steps.length), 2400);
    }
  }

  // Bus ETA subtle cycling readout
  const etaEl = document.getElementById('bus-eta');
  if (etaEl && !prefersReducedMotion) {
    const etas = ['04 min', '03 min', '02 min', 'Arriving', '06 min'];
    let i = 0;
    setInterval(() => {
      i = (i + 1) % etas.length;
      etaEl.textContent = etas[i];
    }, 2800);
  }

  /* ---------------- Copy to Clipboard ---------------- */
  document.addEventListener('click', async (e) => {
    const btn = e.target.closest('[data-copy]');
    if (!btn) return;
    const text = btn.dataset.copy;
    try {
      await navigator.clipboard.writeText(text);
      showToast(`Copied: ${text}`);
      if (btn.classList.contains('copy-btn')) {
        const orig = btn.textContent;
        btn.textContent = 'Copied ✓';
        setTimeout(() => (btn.textContent = orig), 1600);
      }
    } catch {
      showToast('Copy failed — please copy manually');
    }
  });

  /* ---------------- Analytics Event Tracking (Flask API) ---------------- */
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('.track-btn');
    if (!btn || !btn.dataset.track) return;
    fetch(`/api/track/${encodeURIComponent(btn.dataset.track)}`, { method: 'POST' }).catch(() => {});
  });

  /* ---------------- Modals ---------------- */
  function openModal(id) {
    const m = document.getElementById(id);
    if (!m) return;
    m.classList.add('open');
    m.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeModal(id) {
    const m = document.getElementById(id);
    if (!m) return;
    m.classList.remove('open');
    m.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (id === 'doc-modal') {
      const iframe = document.getElementById('dm-iframe');
      if (iframe) iframe.src = '';
    }
  }

  document.querySelectorAll('[data-close-modal]').forEach((btn) => {
    btn.addEventListener('click', () => closeModal(btn.dataset.closeModal));
  });

  document.querySelectorAll('.modal-backdrop').forEach((backdrop) => {
    backdrop.addEventListener('click', (e) => {
      if (e.target === backdrop) closeModal(backdrop.id);
    });
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeModal('project-modal');
      closeModal('doc-modal');
    }
  });

  // Project Architecture Modal
  let projectsData = [];
  try {
    projectsData = JSON.parse(document.getElementById('portfolio-projects-data')?.textContent || '[]');
  } catch { projectsData = []; }

  document.querySelectorAll('.open-project-modal').forEach((btn) => {
    btn.addEventListener('click', () => {
      const proj = projectsData[parseInt(btn.dataset.projectIndex, 10)];
      if (!proj) return;
      document.getElementById('pm-kicker').textContent = `${proj.index} · ${proj.category} · ${proj.duration}`;
      document.getElementById('pm-title').textContent = proj.title;
      document.getElementById('pm-subtitle').textContent = proj.subtitle;
      document.getElementById('pm-desc').textContent = proj.short_desc;

      const flowEl = document.getElementById('pm-flow');
      flowEl.innerHTML = proj.flow
        .map(
          (f) =>
            `<div class="mf-card"><span class="mf-step mono">STEP ${f.step}</span><strong>${f.title}</strong><p>${f.desc}</p></div>`
        )
        .join('');

      document.getElementById('pm-highlights').innerHTML = proj.highlights
        .map((h) => `<span class="pill-chip">${h}</span>`)
        .join('');

      document.getElementById('pm-tech').innerHTML = proj.tech
        .map((t) => `<span class="tech-pill mono">${t}</span>`)
        .join('');

      document.getElementById('pm-live-link').href = proj.live_url;
      openModal('project-modal');
    });
  });

  // Certificate & Resume Preview Modal
  function openDocModal({ title, idLabel, embedUrl, driveUrl, verifyUrl }) {
    document.getElementById('dm-title').textContent = title;
    document.getElementById('dm-id').textContent = idLabel ? `CREDENTIAL · ${idLabel}` : 'DOCUMENT PREVIEW';
    document.getElementById('dm-drive').href = driveUrl;
    const verifyBtn = document.getElementById('dm-verify');
    if (verifyUrl) {
      verifyBtn.href = verifyUrl;
      verifyBtn.style.display = 'inline-flex';
    } else {
      verifyBtn.style.display = 'none';
    }
    document.getElementById('dm-iframe').src = embedUrl;
    openModal('doc-modal');
  }

  document.querySelectorAll('.open-cert-modal').forEach((btn) => {
    btn.addEventListener('click', () => {
      openDocModal({
        title: btn.dataset.certTitle,
        idLabel: btn.dataset.certId,
        embedUrl: btn.dataset.certEmbed,
        driveUrl: btn.dataset.certDrive,
        verifyUrl: btn.dataset.certVerify || '',
      });
    });
  });

  let resumeData = null;
  try {
    resumeData = JSON.parse(document.getElementById('portfolio-resume-data')?.textContent || 'null');
  } catch { resumeData = null; }

  ['header-resume-btn', 'hero-resume-btn'].forEach((id) => {
    const el = document.getElementById(id);
    if (!el || !resumeData) return;
    el.addEventListener('click', () => {
      fetch('/api/track/resume_clicks', { method: 'POST' }).catch(() => {});
      openDocModal({
        title: resumeData.title,
        idLabel: resumeData.id,
        embedUrl: resumeData.embed,
        driveUrl: resumeData.drive,
        verifyUrl: '',
      });
    });
  });

  /* ---------------- Contact Form Submission (Flask API) ---------------- */
  const form = document.getElementById('contact-form');
  const feedback = document.getElementById('form-feedback');
  const submitBtn = document.getElementById('cf-submit');

  if (form && feedback && submitBtn) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      feedback.className = 'form-feedback';
      feedback.textContent = '';

      const payload = {
        name: form.name.value.trim(),
        email: form.email.value.trim(),
        subject: form.subject.value.trim(),
        message: form.message.value.trim(),
        website: form.website.value,
      };

      submitBtn.classList.add('loading');
      submitBtn.disabled = true;

      try {
        const res = await fetch('/api/contact', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload),
        });
        const data = await res.json();

        if (res.ok && data.ok) {
          feedback.className = 'form-feedback ok';
          feedback.textContent = data.message;
          form.reset();
          showToast('Message delivered ✓');
        } else {
          feedback.className = 'form-feedback err';
          feedback.textContent = (data.errors && data.errors.join(' ')) || data.message || 'Please check your inputs.';
        }
      } catch {
        feedback.className = 'form-feedback err';
        feedback.textContent = 'Network error. Please try emailing or messaging on WhatsApp directly.';
      } finally {
        submitBtn.classList.remove('loading');
        submitBtn.disabled = false;
      }
    });
  }
})();
