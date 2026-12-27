# Problem Framing Card — P01: Network Flow Triage

> Complete all 4 sections with your partner before writing ML code.
> Keep it in plain operational English — no ML jargon needed yet!

---

## 1. Operational Goal
- **What decision does this support?**
  <!-- TODO: e.g., Flag suspicious network flows for analyst review -->

- **Who acts on the alert?**
  <!-- TODO: e.g., Duty Officer / SOC Analyst -->

---

## 2. What to Predict
- **Which column is the answer (label)?**
  <!-- TODO: Check docs/data_dictionary.md -->

- **What are the possible outcomes?**
  - Normal: `...`
  - Suspicious / Attack: `...`

---

## 3. Which Mistake Hurts More? *(No ML metrics needed yet!)*
Think about the two ways a system can be wrong:
- **Missed Attack (False Negative):** Real threat slips through unnoticed.
  - *What happens in real life?*
    <!-- TODO -->

- **False Alarm (False Positive):** Normal traffic flagged as suspicious.
  - *What happens in real life?*
    <!-- TODO -->

- **Bottom line:** Which mistake hurts the team more right now? *(We'll map this to formal ML metrics on Day 3!)*
  <!-- TODO -->

---

## 4. What Must We Exclude? *(No Data Leakage!)*
- **Columns we must DROP before modeling** (IDs, machine-specific info, or exact time clues that would let a model cheat):
  - `...`
  - `...`
  - `...`

- **Examples of safe clues known *at prediction time*:**
  - `...`
  - `...`
  - `...`

---

## 5. Out of Scope for Day 1
- Model training & tuning (Days 3–4)
- Live API serving (Days 5–6)
- Local LLM explanations with Ollama (Days 9–11)