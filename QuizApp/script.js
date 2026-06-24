const quizForm = document.getElementById('quiz-form');
const result = document.getElementById('result');

const answers = {
  q1: 'a',
  q2: 'b',
  q3: 'c'
};

quizForm.addEventListener('submit', function (e) {
  e.preventDefault();

  let score = 0;
  const formData = new FormData(quizForm);

  for (const [question, correctAnswer] of Object.entries(answers)) {
    if (formData.get(question) === correctAnswer) {
      score++;
    }
  }

  result.textContent = `You scored ${score} out of ${Object.keys(answers).length}!`;
});