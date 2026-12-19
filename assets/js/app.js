/* ==========================================================================
   Power BI Desktop Eğitim Platformu – Etkileşim ve Navigasyon Motoru
   file:// ve GitHub Pages üzerinde harici sunucu/fetch olmadan çalışır.
   ========================================================================== */

(function () {
  "use strict";

  const STORAGE_KEY = "pbi_tr_completed_modules_v1";
  const THEME_KEY = "pbi_tr_theme_v1";

  const body = document.body;
  const currentModuleId = body.dataset.moduleId ? Number(body.dataset.moduleId) : null;
  const isModulePage = currentModuleId !== null;
  const prefix = isModulePage ? "../" : "";
  const modules = Array.isArray(window.PBI_MODULES) ? window.PBI_MODULES : [];

  function getCompleted() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      const parsed = raw ? JSON.parse(raw) : [];
      return new Set(Array.isArray(parsed) ? parsed.map(Number) : []);
    } catch {
      return new Set();
    }
  }

  function saveCompleted(set) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(Array.from(set).sort((a, b) => a - b)));
    } catch {
      /* file:// özel gizlilik modunda sessizce geç */
    }
  }

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    const btn = document.getElementById("themeToggle");
    if (btn) {
      btn.textContent = theme === "dark" ? "☀️ Aydınlık" : "🌙 Karanlık";
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    }
  }

  function initTheme() {
    let saved = "light";
    try {
      saved = localStorage.getItem(THEME_KEY) || "light";
    } catch {
      saved = "light";
    }
    applyTheme(saved);
    const btn = document.getElementById("themeToggle");
    if (btn) {
      btn.addEventListener("click", () => {
        const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
        applyTheme(next);
        try { localStorage.setItem(THEME_KEY, next); } catch {}
        reRenderMermaid();
      });
    }
  }

  function updateProgressUI() {
    const done = getCompleted();
    const total = modules.length || 19;
    const count = done.size;
    const pct = Math.round((count / total) * 100);

    const textEl = document.getElementById("progressText");
    const fillEl = document.getElementById("progressFill");
    if (textEl) textEl.textContent = `${count} / ${total} Modül (%${pct})`;
    if (fillEl) fillEl.style.width = `${pct}%`;

    // Modül tamamlama butonu durumu
    const toggleBtn = document.getElementById("completeToggleBtn");
    if (toggleBtn && isModulePage) {
      const isDone = done.has(currentModuleId);
      toggleBtn.textContent = isDone ? "✓ Modül Tamamlandı (Geri Al)" : "✓ Modülü Tamamlandı İşaretle";
      toggleBtn.classList.toggle("btn-success", isDone);
      toggleBtn.classList.toggle("btn-primary", !isDone);
    }

    // Kenar çubuğu rozetlerini güncelle
    document.querySelectorAll(".nav-item a[data-mod-id]").forEach((a) => {
      const id = Number(a.dataset.modId);
      const numEl = a.querySelector(".nav-num");
      const isDone = done.has(id);
      a.classList.toggle("done", isDone);
      if (numEl) numEl.textContent = isDone ? "✓" : String(id).padStart(2, "0");
    });

    // Ana sayfa akıllı "Devam Et" butonu ve ilerleme kartı
    const resumeBtn = document.getElementById("resumeCourseBtn");
    if (resumeBtn && modules.length) {
      const nextMod = count === total ? modules[modules.length - 1] : (modules.find((m) => !done.has(m.id)) || modules[0]);
      if (nextMod) {
        resumeBtn.href = `modules/${nextMod.slug}`;
        resumeBtn.textContent =
          count === 0
            ? "▶ Modül 1’den Başla"
            : count === total
              ? "🎉 Tekrar İncele (Modül 19)"
              : `▶ Kaldığın Yerden Devam Et (Modül ${nextMod.id})`;
      }
    }
    const homeProgVal = document.getElementById("homeProgressVal");
    if (homeProgVal) homeProgVal.textContent = `${count} / ${total} (%${pct})`;
  }

  function initHomePage() {
    const grid = document.getElementById("homeModuleGrid");
    if (!grid) return;

    let activeGroup = "ALL";
    let searchQuery = "";

    function renderGrid() {
      const done = getCompleted();
      const q = searchQuery.trim().toLocaleLowerCase("tr-TR");
      const filtered = modules.filter((m) => {
        if (activeGroup === "DONE" && !done.has(m.id)) return false;
        if (activeGroup === "TODO" && done.has(m.id)) return false;
        if (!["ALL", "DONE", "TODO"].includes(activeGroup) && m.group !== activeGroup) return false;
        if (q) {
          const hay = `${m.id} ${m.title} ${m.summary || ""} ${m.group} ${m.keywords}`.toLocaleLowerCase("tr-TR");
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      if (!filtered.length) {
        grid.innerHTML = `<div class="nav-empty" style="grid-column:1/-1;">Seçili filtre veya arama kriteriyle eşleşen modül bulunamadı.</div>`;
        return;
      }

      grid.innerHTML = filtered
        .map((m) => {
          const isDone = done.has(m.id);
          const tagsHtml = (m.tags || []).map((t) => `<span class="tag-chip">${escapeHtml(t)}</span>`).join("");
          return `<a class="module-card ${isDone ? "is-done" : ""}" href="modules/${m.slug}">
            <div>
              <div class="module-card-top">
                <span class="badge ${isDone ? "badge-ok" : "badge-brand"}">${isDone ? "✓ Tamamlandı" : `Modül ${String(m.id).padStart(2, "0")}`}</span>
                <span class="badge">⏱ ${escapeHtml(m.duration)}</span>
              </div>
              <h3 class="module-card-title">${escapeHtml(m.title)}</h3>
              <p class="module-card-desc">${escapeHtml(m.summary || "")}</p>
            </div>
            <div class="module-card-tags">${tagsHtml}</div>
          </a>`;
        })
        .join("");
    }

    document.querySelectorAll(".filter-pill[data-group]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".filter-pill[data-group]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        activeGroup = btn.dataset.group;
        renderGrid();
      });
    });

    const homeSearch = document.getElementById("homeSearchInput");
    if (homeSearch) {
      homeSearch.addEventListener("input", (e) => {
        searchQuery = e.target.value;
        renderGrid();
      });
    }

    const resetBtn = document.getElementById("resetProgressBtn");
    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        if (window.confirm("Tüm modül tamamlama ilerlemenizi sıfırlamak istediğinizden emin misiniz?")) {
          saveCompleted(new Set());
          updateProgressUI();
          renderGrid();
        }
      });
    }

    renderGrid();
  }

  function renderSidebar(filterText = "") {
    const container = document.getElementById("sidebarNav");
    if (!container) return;

    const query = filterText.trim().toLocaleLowerCase("tr-TR");
    const done = getCompleted();
    const groups = new Map();

    modules.forEach((m) => {
      const haystack = `${m.id} ${m.title} ${m.group} ${m.keywords}`.toLocaleLowerCase("tr-TR");
      if (query && !haystack.includes(query)) return;
      if (!groups.has(m.group)) groups.set(m.group, []);
      groups.get(m.group).push(m);
    });

    if (groups.size === 0) {
      container.innerHTML = `<div class="nav-empty">“${escapeHtml(filterText)}” ile eşleşen modül bulunamadı.</div>`;
      return;
    }

    let html = "";
    groups.forEach((items, groupName) => {
      html += `<div class="nav-group"><div class="nav-group-title">${escapeHtml(groupName)}</div><ul class="nav-list">`;
      items.forEach((m) => {
        const href = isModulePage ? m.slug : `modules/${m.slug}`;
        const activeCls = m.id === currentModuleId ? " active" : "";
        const doneCls = done.has(m.id) ? " done" : "";
        const plannedCls = !m.ready ? " planned" : "";
        const badgeText = done.has(m.id) ? "✓" : String(m.id).padStart(2, "0");
        const suffix = m.ready ? "" : " (Yakında)";
        html += `<li class="nav-item">
          <a href="${href}" data-mod-id="${m.id}" class="${(activeCls + doneCls + plannedCls).trim()}" ${m.id === currentModuleId ? 'aria-current="page"' : ""}>
            <span class="nav-num">${badgeText}</span>
            <span>${escapeHtml(m.title)}${suffix}</span>
          </a>
        </li>`;
      });
      html += `</ul></div>`;
    });

    container.innerHTML = html;

    // Aktif modülü görünür alana kaydır
    const activeLink = container.querySelector("a.active");
    if (activeLink && !query) {
      activeLink.scrollIntoView({ block: "nearest" });
    }
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function initShell() {
    const topbar = document.getElementById("appTopbar");
    if (topbar) {
      topbar.innerHTML = `
        <div class="topbar-left">
          <button id="menuToggle" class="menu-toggle" type="button" aria-label="Menüyü aç veya kapat" aria-expanded="false">☰</button>
          <a class="brand-link" href="${prefix}index.html">
            <span class="brand-icon">BI</span>
            <span>Power BI Desktop – Uygulamalı Türkçe Eğitim</span>
          </a>
        </div>
        <div class="topbar-right">
          <div class="progress-widget" aria-live="polite">
            <span id="progressText">0 / 19 Modül (%0)</span>
            <div class="progress-track" aria-hidden="true"><div id="progressFill" class="progress-fill"></div></div>
          </div>
          <button id="themeToggle" class="icon-btn" type="button" aria-pressed="false">🌙 Karanlık</button>
        </div>
      `;
    }

    const sidebar = document.getElementById("appSidebar");
    if (sidebar) {
      sidebar.innerHTML = `
        <div class="sidebar-search">
          <input id="moduleSearch" type="search" placeholder="Modül, DAX, M veya kavram ara..." aria-label="Modül ara">
        </div>
        <a class="nav-home-link ${!isModulePage ? "active" : ""}" href="${prefix}index.html">🏠 Ana Sayfa ve Yol Haritası</a>
        <nav id="sidebarNav" aria-label="Eğitim modülleri"></nav>
      `;
    }

    // Mobil çekmece kontrolü
    const menuBtn = document.getElementById("menuToggle");
    const backdrop = document.getElementById("sidebarBackdrop");
    function setDrawer(open) {
      if (!sidebar || !backdrop || !menuBtn) return;
      sidebar.classList.toggle("open", open);
      backdrop.classList.toggle("open", open);
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    }
    if (menuBtn) menuBtn.addEventListener("click", () => setDrawer(!sidebar.classList.contains("open")));
    if (backdrop) backdrop.addEventListener("click", () => setDrawer(false));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && sidebar && sidebar.classList.contains("open")) {
        setDrawer(false);
        if (menuBtn) menuBtn.focus();
      }
    });

    const searchInput = document.getElementById("moduleSearch");
    if (searchInput) {
      searchInput.addEventListener("input", (e) => renderSidebar(e.target.value));
    }

    renderSidebar();
  }

  function initCompletionButton() {
    const btn = document.getElementById("completeToggleBtn");
    if (btn && isModulePage) {
      btn.addEventListener("click", () => {
        const done = getCompleted();
        if (done.has(currentModuleId)) done.delete(currentModuleId);
        else done.add(currentModuleId);
        saveCompleted(done);
        updateProgressUI();
      });
    }

    const nextCompleteBtn = document.getElementById("completeAndNextBtn");
    if (nextCompleteBtn && isModulePage) {
      nextCompleteBtn.addEventListener("click", () => {
        const done = getCompleted();
        done.add(currentModuleId);
        saveCompleted(done);
      });
    }
  }

  function buildInPageTOC() {
    const tocList = document.getElementById("inPageToc");
    if (!tocList) return;
    const sections = document.querySelectorAll(".lesson-section[id]");
    let html = "";
    sections.forEach((sec) => {
      const h2 = sec.querySelector(".section-header h2");
      const num = sec.querySelector(".section-num");
      if (!h2) return;
      const label = num ? `${num.textContent.trim()}. ${h2.textContent.trim()}` : h2.textContent.trim();
      html += `<li><a href="#${sec.id}">${escapeHtml(label)}</a></li>`;
    });
    tocList.innerHTML = html;
  }

  function highlightCode(text, lang) {
    const l = (lang || "").toLowerCase();
    // Token koruma yaklaşımı (string & comment önce yakalanır)
    const placeholders = [];
    function hold(cls, content) {
      const idx = placeholders.length;
      placeholders.push(`<span class="${cls}">${escapeHtml(content)}</span>`);
      return `@@TOK_${idx}@@`;
    }

    let safe = text;
    if (l === "m" || l.includes("power query")) {
      safe = safe.replace(/\/\/[^\n]*/g, (m) => hold("tok-cmt", m));
      safe = safe.replace(/"(?:[^"]|"")*"/g, (m) => hold("tok-str", m));
      safe = escapeHtml(safe);
      safe = safe.replace(/\b(let|in|each|if|then|else|try|otherwise|and|or|not|null|true|false|type|as|meta)\b/g, '<span class="tok-kw">$1</span>');
      safe = safe.replace(/\b((?:Table|Text|Date|Number|List|Csv|File|Folder|Value|Int64|Currency|RoundingMode|Replacer|Splitter|JoinKind|QuoteStyle)\.[A-Za-z0-9_]+)\b/g, '<span class="tok-fn">$1</span>');
      safe = safe.replace(/\b(\d+(?:\.\d+)?)\b/g, '<span class="tok-num">$1</span>');
    } else if (l.includes("dax")) {
      safe = safe.replace(/--[^\n]*/g, (m) => hold("tok-cmt", m));
      safe = safe.replace(/\/\/[^\n]*/g, (m) => hold("tok-cmt", m));
      safe = safe.replace(/"[^"]*"/g, (m) => hold("tok-str", m));
      safe = escapeHtml(safe);
      safe = safe.replace(/\b(VAR|RETURN|EVALUATE|DEFINE|MEASURE|ORDER BY|ASC|DESC|TRUE|FALSE|BLANK|NOT|IN)\b/g, '<span class="tok-kw">$1</span>');
      safe = safe.replace(/\b(INFO\.VIEW\.[A-Z]+|CALCULATE|CALCULATETABLE|KEEPFILTERS|FILTER|ALL|ALLEXCEPT|ALLSELECTED|REMOVEFILTERS|SUM|SUMX|AVERAGE|AVERAGEX|COUNTROWS|DISTINCTCOUNT|DIVIDE|IF|SWITCH|RELATED|RELATEDTABLE|SELECTEDVALUE|USERELATIONSHIP|SAMEPERIODLASTYEAR|TOTALYTD|DATEADD|DATESYTD|PREVIOUSMONTH|CALENDAR|CALENDARAUTO|SUMMARIZECOLUMNS|VALUES|ISBLANK|ROUND|ABS|MAX|MIN|DATE|YEAR|QUARTER|MONTH|FORMAT|ADDCOLUMNS|SELECTCOLUMNS|ROW|INTERSECT)\b/g, '<span class="tok-fn">$1</span>');
      safe = safe.replace(/\b(\d+(?:\.\d+)?)\b/g, '<span class="tok-num">$1</span>');
    } else if (l === "json") {
      safe = safe.replace(/"(?:[^"\\]|\\.)*"/g, (m) => hold("tok-str", m));
      safe = escapeHtml(safe);
      safe = safe.replace(/\b(true|false|null)\b/g, '<span class="tok-kw">$1</span>');
      safe = safe.replace(/\b(\d+(?:\.\d+)?)\b/g, '<span class="tok-num">$1</span>');
    } else {
      safe = escapeHtml(safe);
    }

    return safe.replace(/@@TOK_(\d+)@@/g, (_, idx) => placeholders[Number(idx)]);
  }

  function initCodeBlocks() {
    document.querySelectorAll(".code-block").forEach((block) => {
      const codeEl = block.querySelector("pre code");
      const lang = block.dataset.lang || "";
      if (!codeEl) return;
      const rawText = codeEl.textContent;
      if (lang) {
        codeEl.innerHTML = highlightCode(rawText, lang);
      }
      const btn = block.querySelector(".copy-btn");
      if (btn) {
        btn.addEventListener("click", () => {
          const onCopied = () => {
            btn.textContent = "✓ Kopyalandı";
            btn.classList.add("copied");
            setTimeout(() => {
              btn.textContent = "Kopyala";
              btn.classList.remove("copied");
            }, 1800);
          };
          if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(rawText).then(onCopied).catch(() => fallbackCopy(rawText, onCopied));
          } else {
            fallbackCopy(rawText, onCopied);
          }
        });
      }
    });
  }

  function fallbackCopy(text, cb) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      cb();
    } finally {
      document.body.removeChild(ta);
    }
  }

  function initQuizzes() {
    document.querySelectorAll(".quiz-item").forEach((item) => {
      const correctIdx = Number(item.dataset.correct);
      const explanation = item.dataset.explanation || "";
      const options = item.querySelectorAll(".quiz-opt");
      const fb = item.querySelector(".quiz-feedback");

      options.forEach((btn, idx) => {
        btn.addEventListener("click", () => {
          options.forEach((b) => b.classList.remove("is-correct", "is-wrong"));
          const ok = idx === correctIdx;
          btn.classList.add(ok ? "is-correct" : "is-wrong");
          if (!ok && options[correctIdx]) {
            options[correctIdx].classList.add("is-correct");
          }
          if (fb) {
            fb.className = `quiz-feedback show ${ok ? "ok" : "err"}`;
            fb.innerHTML = `<strong>${ok ? "Doğru!" : "Yanlış yanıt."}</strong> ${escapeHtml(explanation)}`;
          }
        });
      });
    });
  }

  function initMermaid() {
    const nodes = document.querySelectorAll(".mermaid");
    if (!nodes.length) return;
    nodes.forEach((el) => {
      if (!el.dataset.mermaidSrc) {
        el.dataset.mermaidSrc = el.textContent.trim();
      }
    });
    if (window.mermaid) {
      try {
        window.mermaid.initialize({
          startOnLoad: false,
          theme: document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "default",
          securityLevel: "loose"
        });
        window.mermaid.run({ nodes });
        return;
      } catch {
        /* fallback'e düş */
      }
    }
    // Çevrimdışı ortamda Mermaid yüklenemediyse temiz metin diyagramı göster
    nodes.forEach((el) => {
      el.classList.add("mermaid-fallback");
    });
  }

  function reRenderMermaid() {
    if (!window.mermaid) return;
    const nodes = document.querySelectorAll(".mermaid[data-mermaid-src]");
    if (!nodes.length) return;
    nodes.forEach((el) => {
      el.removeAttribute("data-processed");
      el.textContent = el.dataset.mermaidSrc;
    });
    initMermaid();
  }

  document.addEventListener("DOMContentLoaded", () => {
    initShell();
    initTheme();
    initHomePage();
    updateProgressUI();
    initCompletionButton();
    buildInPageTOC();
    initCodeBlocks();
    initQuizzes();
    setTimeout(initMermaid, 150);
  });
})();
