const question = document.querySelector("[data-sample-question]");
const feedback = question.querySelector("[data-feedback]");
const answers = [...question.querySelectorAll("[data-answer]")];

question.hidden = false;

for (const answer of answers) {
  answer.addEventListener("click", () => {
    for (const option of answers) {
      option.setAttribute("aria-pressed", String(option === answer));
    }

    const isCorrect = answer.dataset.answer === "hello";
    const prefix = isCorrect ? "そのとおり。" : "惜しい。";
    feedback.textContent = prefix + "「你好！」は「こんにちは！」です。";
  });
}
