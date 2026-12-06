(() => {
  "use strict";

  const bot = document.querySelector("#bit-byte-bot");
  if (!bot) return;

  const sprite = bot.querySelector(".bot-sprite");
  const toggle = bot.querySelector(".bot-toggle");
  const reopen = document.querySelector("#bit-byte-bot-reopen");

  if (!sprite || !toggle || !reopen) return;

  sprite.setAttribute("role", "button");
  sprite.setAttribute("tabindex", "0");
  sprite.setAttribute("aria-label", "Interagir com Bit Byte Bot");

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
  let idleMoveTimer = null;
  let mobileStateTimer = null;
  let desktopWanderTimer = null;
  let desktopStateTimer = null;
  let reactTimer = null;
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

    if (mobile.matches) {
      clearTimeout(reactTimer);
      clearTimeout(mobileStateTimer);

      if (nextState === "sleep") {
        clearTimeout(idleMoveTimer);
        clearTimeout(movementTimer);

        if (animationFrame) {
          cancelAnimationFrame(animationFrame);
          animationFrame = null;
        }

        target = { ...position };
      }
    } else if (nextState === "sleep") {
      clearTimeout(desktopWanderTimer);
      clearTimeout(desktopStateTimer);

      if (animationFrame) {
        cancelAnimationFrame(animationFrame);
        animationFrame = null;
      }

      target = { ...position };
    }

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
      const timer = setTimeout(() => {
        if (!hidden && state === "react") {
          setState("idle");

          if (mobile.matches) {
            scheduleMobileWander();
          }
        }
      }, 1500);

      if (mobile.matches) {
        reactTimer = timer;
      }
    }
  }

  function resetInactivity() {
    clearTimeout(inactivityTimer);

    if (hidden) return;

    if (mobile.matches) {
      clearTimeout(idleMoveTimer);
      clearTimeout(mobileStateTimer);
      clearTimeout(reactTimer);
    } else {
      clearTimeout(desktopWanderTimer);
      clearTimeout(desktopStateTimer);
    }

    inactivityTimer = setTimeout(() => {
      setState("sleep");
    }, INACTIVITY_LIMIT);

    if (mobile.matches && state !== "sleep") {
      scheduleMobileWander();
    } else if (!mobile.matches && state !== "sleep") {
      scheduleDesktopWander();
    }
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

  function getRandomMobilePosition() {
    const margin = 12;

    const maxX = Math.max(
      margin,
      window.innerWidth - bot.offsetWidth - margin
    );

    const maxY = Math.max(
      margin,
      window.innerHeight - bot.offsetHeight - margin
    );

    return clampPosition(
      margin + Math.random() * (maxX - margin),
      margin + Math.random() * (maxY - margin)
    );
  }

  function getRandomDesktopPosition() {
    const margin = 12;

    const maxX = Math.max(
      margin,
      window.innerWidth - bot.offsetWidth - margin
    );

    const maxY = Math.max(
      margin,
      window.innerHeight - bot.offsetHeight - margin
    );

    return clampPosition(
      margin + Math.random() * (maxX - margin),
      margin + Math.random() * (maxY - margin)
    );
  }

  function scheduleDesktopWander() {
    clearTimeout(desktopWanderTimer);

    if (hidden || mobile.matches || reducedMotion.matches || state === "sleep") {
      return;
    }

    const delay = 10000 + Math.random() * 8000;

    desktopWanderTimer = setTimeout(() => {
      if (hidden || mobile.matches || reducedMotion.matches || state === "sleep") {
        return;
      }

      target = getRandomDesktopPosition();
      scheduleMove();
      setState("walk");

      clearTimeout(desktopStateTimer);

      desktopStateTimer = setTimeout(() => {
        if (hidden || mobile.matches || state !== "walk") {
          scheduleDesktopWander();
          return;
        }

        setState("curious");

        desktopStateTimer = setTimeout(() => {
          if (!hidden && !mobile.matches && state === "curious") {
            setState("idle");
          }

          scheduleDesktopWander();
        }, 1300);

      }, 1100);

    }, delay);
  }

  function scheduleMobileWander() {
    clearTimeout(idleMoveTimer);

    if (hidden || !mobile.matches || reducedMotion.matches || state === "sleep") {
      return;
    }

    const delay = 10000 + Math.random() * 8000;

    idleMoveTimer = setTimeout(() => {
      if (hidden || !mobile.matches || reducedMotion.matches || state === "sleep") {
        return;
      }

      target = getRandomMobilePosition();
      scheduleMove();

      setState("walk");

      clearTimeout(mobileStateTimer);

      mobileStateTimer = setTimeout(() => {
        if (hidden || !mobile.matches || state !== "walk") {
          scheduleMobileWander();
          return;
        }

        setState("curious");

        mobileStateTimer = setTimeout(() => {
          if (!hidden && mobile.matches && state === "curious") {
            setState("idle");
          }

          scheduleMobileWander();
        }, 1300);

      }, 1100);

    }, delay);
  }

  let lastMobileScrollY = window.scrollY;

  function onMobileScroll() {
    if (hidden || !mobile.matches || reducedMotion.matches) return;

    resetInactivity();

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
    scheduleMobileWander();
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
    clearTimeout(idleMoveTimer);
    clearTimeout(mobileStateTimer);
    clearTimeout(reactTimer);
    clearTimeout(desktopWanderTimer);
    clearTimeout(desktopStateTimer);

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
    scheduleMobileWander();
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

  function onBotTap(event) {
    if (!mobile.matches || hidden) return;

    event.preventDefault();
    event.stopPropagation();

    setState("react");
    resetInactivity();

    target = getRandomMobilePosition();
    scheduleMove();
    scheduleMobileWander();
  }

  function onBotKeydown(event) {
    if (
      !mobile.matches ||
      (event.key !== "Enter" && event.key !== " ")
    ) return;

    onBotTap(event);
  }

  sprite.addEventListener("click", onBotTap);
  sprite.addEventListener("keydown", onBotKeydown);

  toggle.addEventListener("click", hideBot);
  reopen.addEventListener("click", showBot);

  document.addEventListener("click", onPageClick);

  document.addEventListener("pointermove", onPointerMove, {
    passive: true
  });

  window.addEventListener("scroll", onMobileScroll, {
    passive: true
  });

  document.addEventListener("pointerdown", (event) => {
    if (hidden) return;

    resetInactivity();

    if (!mobile.matches || reducedMotion.matches) return;

    const element = event.target instanceof Element
      ? event.target
      : null;

    if (
      element &&
      element.closest(
        "#bit-byte-bot, #bit-byte-bot-reopen, a, button, input, textarea, select, label, [role='button']"
      )
    ) {
      return;
    }

    target = getRandomMobilePosition();
    scheduleMove();
    scheduleMobileWander();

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
  scheduleMobileWander();
})();
