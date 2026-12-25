**I build LLM apps, and the gateway that keeps them answering when a provider goes down.**<br>
Final-year CSE (AI) student in Chennai, looking for software and AI engineer roles.<br>
[Try the live demo](https://switchboard-0yiw.onrender.com) | [LinkedIn](https://www.linkedin.com/in/venkatesh-b-889157319) | [venkatkbs14@gmail.com](mailto:venkatkbs14@gmail.com)

<p align="center">
  <a href="https://switchboard-0yiw.onrender.com"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/roof-still.svg"><img src="assets/roof.svg" width="100%" align="top" alt="Venkatesh B, final-year CSE (AI) student in Chennai. Pixel art of a rooftop by the sea: a storm knocks out the Groq tower, and the dish on the roof turns to the OpenRouter tower so calls keep getting answered."></picture></a>
  <a href="https://github.com/venkatesh2801/switchboard"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/exchange-still.svg"><img src="assets/exchange.svg" width="100%" align="top" alt="Third floor, Switchboard: letters ride a belt through the gateway. One machine checks the key, a press covers the email address, a clerk looks for a saved reply, a meter holds the budget, and a tube sends the letter up. A breaker flips to the backup after five misses."></picture></a>
  <a href="https://github.com/venkatesh2801/molecule-insight"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/lab-still.svg"><img src="assets/lab.svg" width="100%" align="top" alt="Second floor, Molecule Insight: a lab where bisphenol A turns in 3D while messages run along its bonds. A claw swaps an OH for NH2 and the four predictions change. Next to it, test data leaks into the training tank; when a robot closes the valve, the error goes from 0.53 to an honest 0.67."></picture></a>
  <a href="https://github.com/namanramji271/legal-research-project"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/library-still.svg"><img src="assets/library.svg" width="100%" align="top" alt="First floor, Legal Research: a library with 481 books, one for each Supreme Court judgment in the app. A robot on a rolling ladder fetches cases, each citation gets a tick, and a departure board turns old IPC section numbers into the new BNS ones, such as 302 to 103(1) for murder."></picture></a>
  <a href="https://www.linkedin.com/in/venkatesh-b-889157319"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/street-still.svg"><img src="assets/street.svg" width="100%" align="top" alt="Street level: a robot pours filter coffee at a stall, letters drop into a red post box, and an auto-rickshaw, a scooter and a bus go by. The painted wall says: Open to work, software and AI engineer."></picture></a>
</p>

Every floor is a real project, and the questions really do travel that way: Legal Research sends them up to Switchboard, which passes them on to a provider. Click a floor to open its code.

### Floor 3: [Switchboard](https://github.com/venkatesh2801/switchboard)

A self-hosted, OpenAI-compatible gateway for LLM calls. It checks keys and limits, hides emails, phone numbers, Aadhaar numbers and PANs before a provider sees them, reuses saved replies, holds a budget, and switches to a backup when a provider keeps failing. **[Break a provider yourself](https://switchboard-0yiw.onrender.com)** and watch the backup answer. It's on a free server, so the first visit can take a minute.

FastAPI, Postgres, Redis, Docker, Prometheus

### Floor 2: [Molecule Insight](https://github.com/venkatesh2801/molecule-insight)

Graph neural networks that predict a molecule's solubility, lipophilicity, hydration energy and toxicity, in an app where you can drag atoms and swap them. While auditing the data I found that all 1,128 molecules of one test set were also in the training data. Without them the error went from 0.53 to an honest 0.67.

PyTorch, Chemprop, RDKit, Flask, React

### Floor 1: [Legal Research](https://github.com/namanramji271/legal-research-project)

Ask about Indian criminal law in old IPC or new BNS section numbers. Answers come from 481 Supreme Court judgments. Every cited case is checked against them, and any citation that can't be verified is flagged. My final-year project, built with [Naman Ramji](https://github.com/namanramji271).

FastAPI, BM25, ChromaDB, React

<sub>The building is drawn in Python: `python scripts/build.py` redraws every picture. It has no JavaScript, only animated SVG, and it stands still if your device is set to reduce motion.</sub>
