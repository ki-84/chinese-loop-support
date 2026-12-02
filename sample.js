const question = document.querySelector("[data-sample-question]");

if (question) {
  const feedback = question.querySelector("[data-feedback]");
  const answers = question.querySelectorAll("[data-answer]");
  question.hidden = false;

  for (const answer of answers) {
    answer.addEventListener("click", () => {
      for (const option of answers) {
        option.setAttribute("aria-pressed", String(option === answer));
      }

      const isCorrect = answer.dataset.answer === "hello";
      feedback.dataset.result = isCorrect ? "correct" : "incorrect";
      const meaning = `你好！ = ${question.dataset.meaning}`;
      feedback.textContent = isCorrect ? `${question.dataset.correct} ${meaning}` : meaning;
    });
  }
}
