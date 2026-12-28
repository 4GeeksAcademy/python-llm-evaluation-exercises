<!-- hide -->

# 🐍 LLM Evaluation at 4Geeks Academy

> By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/python-llm-evaluation-exercises/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

_Estas instrucciones también están disponibles en [Español](https://github.com/4GeeksAcademy/python-llm-evaluation-exercises/blob/main/README.es.md) :es:_

<!-- endhide -->

### 8 auto-graded Python exercises

Is this prompt better than the other one? Learn to answer with numbers: speed, format, right answers and cost. You don't need a key: the models are fake.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001-002` | Measure the wait, and understand what it depends on |
| `003` | Show an answer while it arrives |
| `004-005` | Check if an answer is valid, and if it's right |
| `006-007` | Evaluate with a golden set, and calculate what it costs |
| `008` | Compare two prompts, and decide |

- **Difficulty:** intermediate
- **Duration:** about 3 hours
- **Before you start:** you need functions, lists, dictionaries, JSON files, and to know what a prompt and a token are.

<!-- hide -->

## One-click installation (recommended)

Open in [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-llm-evaluation-exercises).

> Once VS Code is open, LearnPack should start automatically. If it doesn't, run `learnpack start` in the terminal.

## Local installation

1. Make sure you have [Node.js](https://nodejs.org) 18+ and [Python](https://www.python.org) 3.15+ installed.

2. Install LearnPack, the Python plugin and the testing tools:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clone this repository and start the exercises:

```bash
git clone https://github.com/4GeeksAcademy/python-llm-evaluation-exercises.git
cd python-llm-evaluation-exercises
learnpack start
```

<!-- endhide -->

## How are the exercises organized?

Each exercise folder contains:

1. `README.md` / `README.es.md`: the instructions (English / Spanish).
2. `app.py`: the starter code. You write your solution here.
3. A `.json` file in exercises `006` and `008`: the cases and the answers of the model.
4. `test.py`: the automatic grading tests. You don't need to open it, but you can read it if you are stuck.

Click **Run** to execute your `app.py` and **Test** to grade it.

## Keep practicing

- [Data Validation with Pydantic](https://github.com/4GeeksAcademy/python-pydantic-exercises/blob/main/README.md): to check the format with fewer lines.
- [Python Testing](https://github.com/4GeeksAcademy/python-testing-exercises/blob/main/README.md): to review tests that always give the same result.

## Contributors

Thanks to [every contributor](https://github.com/4GeeksAcademy/python-llm-evaluation-exercises/graphs/contributors). Found a typo or a bug? [Open an issue](https://github.com/4GeeksAcademy/python-llm-evaluation-exercises/issues/new).
