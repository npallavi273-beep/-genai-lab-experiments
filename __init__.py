"""Display GenAI lab questions and notebook-ready programs."""
import json
from importlib.resources import files

__version__ = "0.2.0"
_DATA = json.loads(files(__package__).joinpath("experiments.json").read_text(encoding="utf-8"))

def get_code(number):
    return _DATA[str(int(number))]["code"]

def show_code(number):
    item = _DATA[str(int(number))]
    print(f"EXPERIMENT {number}: {item['title']}\nQuestion: {item['question']}\n")
    print(item["code"])

def show_all_codes():
    for number in range(1, 13):
        print("=" * 70)
        show_code(number)

def show_questions():
    for number, item in _DATA.items():
        print(f"{number}. {item['question']}")

def list_experiments():
    for number, item in _DATA.items():
        print(f"{number}. {item['title']}")

def setup_gemini():
    """Reuse an environment key or Colab secret, otherwise prompt securely."""
    import os
    from getpass import getpass
    if not os.getenv("GEMINI_API_KEY"):
        try:
            from google.colab import userdata
            os.environ["GEMINI_API_KEY"] = userdata.get("GEMINI_API_KEY") or ""
        except Exception:
            pass
    if not os.getenv("GEMINI_API_KEY"):
        os.environ["GEMINI_API_KEY"] = getpass("Enter Gemini API Key: ")
    print("Gemini key configured for this runtime.")
