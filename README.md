# Python OOP Principles — Homework

Practice all four OOP principles in Python: Encapsulation, Inheritance, Polymorphism, and Abstraction.

---

## Tasks

| # | File | Topic |
|---|------|-------|
| 1 | `src/task_01_encapsulation.py` | Public/protected/private attrs, `@property`, validation, dunder methods |
| 2 | `src/task_02_inheritance.py` | `super()`, method overriding, class attributes, `isinstance`, MRO |
| 3 | `src/task_03_polymorphism.py` | Method overriding, duck typing, unified interface, `send_all()` |
| 4 | `src/task_04_abstraction.py` | `ABC`, `@abstractmethod`, enforced contracts, `fetch_data()` |

---

## Workflow

### 1. Fork & clone
```bash
# Fork this repo on GitHub, then:
git clone https://github.com/<your-username>/python-oop-principles-homework.git
cd python-oop-principles-homework
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Implement
Open each file in `src/` and replace every `pass  # YOUR CODE HERE` with your implementation.  
**Never edit files in `tests/`.**

### 4. Run tests

Run all tasks:
```bash
./run_tests.sh
# or
python -m pytest -v
```

Run a single task (e.g. task 2):
```bash
./run_tests.sh 2
# or
python -m pytest -v tests/test_task_02_inheritance.py
```

Run a single test function:
```bash
python -m pytest -v tests/test_task_01_encapsulation.py::test_valid_construction
```

### 5. Submit
Push your branch and open a Pull Request.

---

## Rules
- Only edit files in `src/` — never files in `tests/`
- All tests must pass before submitting
- Each task covers specific OOP concepts listed in the table above
