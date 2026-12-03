(() => {
  const toggle = document.querySelector(".menu-toggle");
  const navigation = document.querySelector("#main-navigation");

  if (!toggle || !navigation) return;

  const closeMenu = () => {
    navigation.classList.remove("open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.setAttribute("aria-label", "Abrir menu");
  };

  toggle.addEventListener("click", () => {
    const isOpen = navigation.classList.toggle("open");

    toggle.setAttribute("aria-expanded", String(isOpen));
    toggle.setAttribute(
      "aria-label",
      isOpen ? "Fechar menu" : "Abrir menu"
    );
  });

  navigation.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", closeMenu);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeMenu();
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 900) closeMenu();
  });
})();

/* BIT BYTE CODE LOCAL SEARCH */
(() => {
  const input = document.querySelector("#article-search");
  const results = document.querySelector("#search-results");
  const status = document.querySelector("#search-status");

  if (!input || !results || !status) return;

  const normalize = (value) =>
    String(value || "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .trim();

  const makeElement = (tag, className, value) => {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (value !== undefined) element.textContent = value;
    return element;
  };

  const showEmpty = (message) => {
    results.replaceChildren(
      makeElement("div", "search-empty", message)
    );
  };

  const renderResults = (items) => {
    results.replaceChildren();

    items.forEach((item) => {
      const card = makeElement("article", "search-result");
      const meta = makeElement("div", "search-result-meta");

      meta.append(
        makeElement("span", "", item.date || ""),
        makeElement(
          "span",
          "",
          (item.categories || []).join(" · ")
        )
      );

      const heading = makeElement("h2");
      const link = makeElement("a", "", item.title);
      link.href = item.url;
      heading.append(link);

      const description = makeElement(
        "p",
        "",
        item.description || "Sem descrição disponível."
      );

      const tags = makeElement("div", "search-result-tags");

      [...(item.tags || [])].forEach((tag) => {
        tags.append(makeElement("span", "", "#" + tag));
      });

      card.append(meta, heading, description, tags);
      results.append(card);
    });
  };

  const indexUrl = input.dataset.indexUrl;

  fetch(indexUrl)
    .then((response) => {
      if (!response.ok) throw new Error("Falha ao carregar índice");
      return response.json();
    })
    .then((articles) => {
      status.textContent =
        articles.length + " artigo(s) disponível(is) para pesquisa.";

      if (!articles.length) {
        status.textContent = "Ainda não há artigos publicados.";
      }

      input.addEventListener("input", () => {
        const query = normalize(input.value);

        if (!query) {
          results.replaceChildren();
          status.textContent =
            articles.length + " artigo(s) disponível(is) para pesquisa.";
          return;
        }

        const terms = query.split(/\s+/).filter(Boolean);

        const matches = articles.filter((article) => {
          const searchable = normalize([
            article.title,
            article.description,
            ...(article.categories || []),
            ...(article.tags || [])
          ].join(" "));

          return terms.every((term) => searchable.includes(term));
        });

        status.textContent =
          matches.length + " resultado(s) encontrado(s).";

        if (!matches.length) {
          showEmpty("Nenhum artigo encontrado para essa pesquisa.");
          return;
        }

        renderResults(matches);
      });
    })
    .catch(() => {
      status.textContent = "Não foi possível carregar a pesquisa.";
      showEmpty("Atualize a página ou tente novamente mais tarde.");
    });
})();
