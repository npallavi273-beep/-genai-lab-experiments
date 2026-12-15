# GenAI lab experiments

Install from this repository using `pip install .` or from a hosted wheel. In Colab:

```python
import genai_lab
genai_lab.show_all_codes()
```

Use `show_code(5)`, `show_questions()` or `list_experiments()`. These display code only. Run experiments separately with their own dependencies. Experiments 5, 7 and 8 use a Gemini key from the runtime environment or a Colab secret named GEMINI_API_KEY; otherwise they prompt securely. Never commit credentials.

Source: nine supplied notebooks. Experiment 2 upload fallback added (original saved output had a missing CSV error); experiment 4 uses direct seq2seq generation; experiment 9 adds installation command; key setup standardized. Experiment 6 retains the original pinned versions and should run in a separate clean runtime. External models and training have not been rerun. Questions 1–6 are descriptive restatements, 7–12 from supplied material.
