# BioAI Research Lab

An educational Streamlit application exploring how AI and machine learning are used in antimicrobial-resistance (AMR) research.

## Features
- Overview of AMR and AI research themes
- Searchable curated reference library with links to original publications
- Interactive chart using clearly labelled **synthetic teaching data**
- Research-question assistant with an offline reference mode
- Optional OpenAI API integration
- Workflow, limitations and references page

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

The app opens in your browser, usually at `http://localhost:8501`.

## Optional language-model integration

The app works without an API key in offline reference mode. To enable generated answers, add a secret named `OPENAI_API_KEY` and optionally `OPENAI_MODEL` in your Streamlit app's settings/secrets. Never put API keys directly in `app.py` or commit them to GitHub.

Example Streamlit secrets:

```toml
OPENAI_API_KEY = "your-key"
OPENAI_MODEL = "gpt-4o-mini"
```

## Deploy to Streamlit Community Cloud

1. Create a GitHub repository and upload `app.py`, `requirements.txt`, `.streamlit/config.toml`, and this README.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Create a new app, select the repository, branch, and `app.py` as the main file.
4. Deploy. Streamlit will provide a public `*.streamlit.app` URL.
5. Test the public link in a private/incognito browser window before submitting it.

Do not upload private keys, patient data, student IDs or other sensitive information.

## Academic and safety notes

- The chart dataset is synthetic and exists only to demonstrate interactive visualization. It is not real surveillance data and must not be cited as a scientific result.
- Paper summaries are short navigation aids. Read and cite the original publications in the final essay.
- This is not a diagnostic tool and must not be used to select antibiotics or guide patient care.
- AI-assisted coding and content should be checked by the student. Keep a record of prompts, code changes, tests and sources for the workflow video/report.

## References included in the app

- Kherabi Y, et al. (2024). *Machine learning to predict antimicrobial resistance: future applications in clinical practice?* Infectious Diseases Now. https://doi.org/10.1016/j.idnow.2024.104864
- Olatunji I, et al. (2024). *Artificial intelligence tools for the identification of antibiotic resistance genes.* Frontiers in Microbiology. https://doi.org/10.3389/fmicb.2024.1437602
- Lv G, Wang Y. (2024). *Machine learning-based antibiotic resistance prediction models: An updated systematic review and meta-analysis.* Technology and Health Care. https://doi.org/10.3233/THC-240119
- Pérez de la Lastra JM, et al. (2024). *From Data to Decisions: Leveraging Artificial Intelligence and Machine Learning in Combating Antimicrobial Resistance.* Journal of Medical Systems. https://doi.org/10.1007/s10916-024-02089-5
- *Assessing computational predictions of antimicrobial resistance phenotypes from microbial genomes* (2024). https://pmc.ncbi.nlm.nih.gov/articles/PMC11070729/
- World Health Organization. (2025). *Global antibiotic resistance surveillance report 2025.* https://www.who.int/publications/i/item/9789240116337
- World Health Organization. (2025). *Global research agenda for antimicrobial resistance in human health.* https://www.who.int/publications/i/item/9789240102309
