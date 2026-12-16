// Rebalance type per card: step text starts at 42px and steps down to 36px (never smaller) until no section overflows.
document.querySelectorAll(".card").forEach((card) => {
  const overflows = () => [...card.querySelectorAll(".sec, ol")].some((el) => el.scrollHeight > el.clientHeight + 1);
  for (let fs = 42; fs >= 36 && overflows(); fs--) card.style.setProperty("--fs", fs - 1 + "px");
});
