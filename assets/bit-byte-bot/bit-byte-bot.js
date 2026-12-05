(() => {
  "use strict";

  const bot = document.querySelector("#bit-byte-bot");
  if (!bot) return;

  const sprite = bot.querySelector(".bot-sprite");
  const toggle = bot.querySelector(".bot-toggle");
  const reopen = document.querySelector("#bit-byte-bot-reopen");

  if (!sprite || !toggle || !reopen) return;

  const base = bot.dataset.base || "/images/bit-byte-bot/";

  const frames = {
    idle: ["idle-01.png", "idle-02.png"],
    walk: ["walk-01.png", "walk-02.png", "walk-03.png", "walk-04.png"],
    curious: ["curious-01.png", "curious-02.png"],
    react: ["react-01.png", "react-02.png"],
    sleep: ["sleep-01.png", "sleep-02.png"]
  };

  const reducedMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
  );

  const mobile = window.matchMedia("(max-width: 600px), (pointer: coarse)");

  const INACTIVITY_LIMIT = 45000;
  const FRAME_SPEED = {
    idle: 1200,
    walk: 150,
    curious: 900,
    react: 250,
    sleep: 1400
  };

  let state = "idle";
  let frameIndex = 0;
  let frameTimer = null;
  let inactivityTimer = null;
  let movementTimer = null;
  let animationFrame = null;
  let hidden = false;
  let lastPointer = null;

  let position = {
    x: window.innerWidth - 140,
    y: window.innerHeight - 160
  };

  let target = { ...position };

  function setFrame() {
    const list = frames[state];
    sprite.src = base + list[frameIndex];
    frameIndex = (frameIndex + 1) % list.length;
  }

  function stopFrames() {
    if (frameTimer) clearInterval(frameTimer);
    frameTimer = null;
  }

  function setState(nextState) {
    if (hidden || !frames[nextState]) return;

    state = nextState;
    frameIndex = 0;

    stopFrames();

    sprite.className = "bot-sprite bot-" + nextState;
    setFrame();

    if (frames[nextState].length > 1 && !reducedMotion.matches) {
      frameTimer = setInterval(
        setFrame,
        FRAME_SPEED[nextState]
      );
    }

    if (nextState === "react") {
      setTimeout(() => {
        if (!hidden && state === "react") {
          setState("idle");
        }
      }, 1500);
    }
  }

  function resetInactivity() {
    clearTimeout(inactivityTimer);

    if (hidden) return;

    inactivityTimer = setTimeout(() => {
      setState("sleep");
    }, INACTIVITY_LIMIT);
  }

  function clampPosition(x, y) {
    const width = bot.offsetWidth;
    const height = bot.offsetHeight;
    const margin = 12;

    return {
      x: Math.max(margin, Math.min(x, window.innerWidth - width - margin)),
      y: Math.max(margin, Math.min(y, window.innerHeight - height - margin))
    };
  }

  function moveBot() {
    animationFrame = null;

    position.x += (target.x - position.x) * 0.12;
    position.y += (target.y - position.y) * 0.12;

    bot.style.left = position.x + "px";
    bot.style.top = position.y + "px";
    bot.style.right = "auto";
    bot.style.bottom = "auto";

    if (
      Math.abs(target.x - position.x) > 1 ||
      Math.abs(target.y - position.y) > 1
    ) {
      animationFrame = requestAnimationFrame(moveBot);
    }
  }

  function scheduleMove() {
    if (!animationFrame) {
      animationFrame = requestAnimationFrame(moveBot);
    }
  }

  let lastMobileScrollY = window.scrollY;

  function onMobileScroll() {
    if (hidden || !mobile.matches || reducedMotion.matches) return;

    const currentY = window.scrollY;
    const distance = currentY - lastMobileScrollY;

    if (Math.abs(distance) < 100) return;

    lastMobileScrollY = currentY;

    const rightPosition = window.innerWidth - bot.offsetWidth - 12;
    const nextY = distance > 0
      ? 20
      : window.innerHeight - bot.offsetHeight - 20;

    target = clampPosition(rightPosition, nextY);
    scheduleMove();
  }

  function onPointerMove(event) {
    if (hidden || mobile.matches || reducedMotion.matches) return;

    const element = document.elementFromPoint(event.clientX, event.clientY);

    if (
      element &&
      element.closest("a, button, input, textarea, select, [role='button']")
    ) {
      return;
    }

    if (lastPointer) {
      const distance = Math.hypot(
        event.clientX - lastPointer.x,
        event.clientY - lastPointer.y
      );

      if (distance < 8) return;
    }

    lastPointer = {
      x: event.clientX,
      y: event.clientY
    };

    const next = clampPosition(
      event.clientX + 48,
      event.clientY + 28
    );

    target = next;
    scheduleMove();

    if (state !== "walk") setState("walk");

    clearTimeout(movementTimer);
    movementTimer = setTimeout(() => {
      if (!hidden && state === "walk") {
        setState("curious");

        movementTimer = setTimeout(() => {
          if (!hidden && state === "curious") {
            setState("idle");
          }
        }, 1800);
      }
    }, 650);

    resetInactivity();
  }

  function hideBot() {
    hidden = true;
    stopFrames();
    clearTimeout(inactivityTimer);
    clearTimeout(movementTimer);

    if (animationFrame) {
      cancelAnimationFrame(animationFrame);
      animationFrame = null;
    }

    bot.classList.add("bot-hidden");
    reopen.hidden = false;
  }

  function showBot() {
    hidden = false;
    bot.classList.remove("bot-hidden");
    reopen.hidden = true;

    setState("idle");
    resetInactivity();
  }

  function onPageClick(event) {
    if (hidden) return;

    const element = event.target instanceof Element
      ? event.target
      : null;

    if (
      !element ||
      element.closest("a, button, input, textarea, select, label, [role='button']")
    ) {
      return;
    }

    setState("react");
    resetInactivity();
  }

  toggle.addEventListener("click", hideBot);
  reopen.addEventListener("click", showBot);

  document.addEventListener("click", onPageClick);

  document.addEventListener("pointermove", onPointerMove, {
    passive: true
  });

  window.addEventListener("scroll", onMobileScroll, {
    passive: true
  });

  document.addEventListener("pointerdown", () => {
    if (!hidden) resetInactivity();
  }, { passive: true });

  document.addEventListener("keydown", () => {
    if (!hidden) resetInactivity();
  });

  window.addEventListener("resize", () => {
    const safe = clampPosition(position.x, position.y);
    position = safe;
    target = safe;
    scheduleMove();
  });

  reducedMotion.addEventListener("change", () => {
    if (reducedMotion.matches) {
      stopFrames();
      sprite.className = "bot-sprite";
    } else {
      setState(state);
    }
  });

  if (mobile.matches || reducedMotion.matches) {
    bot.style.right = "12px";
    bot.style.bottom = "12px";
  }

  if (mobile.matches) {
    position = clampPosition(
      window.innerWidth - bot.offsetWidth - 12,
      window.innerHeight - bot.offsetHeight - 12
    );
    target = { ...position };
  }

  setState("idle");
  resetInactivity();
})();
