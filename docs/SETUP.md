# Setup guide

Do this once each (you **and** your partner). ~30 minutes.

## 1. GitHub: shared code

- [ ] The repo lives on GitHub (public, so Colab can clone it without a password, and it's your portfolio).
- [ ] Add your partner: repo page → **Settings → Collaborators → Add people**.
- [ ] Partner clones it: `git clone https://github.com/<owner>/<repo>.git`

**Workflow:** pull before you start (`git pull`), commit small changes often, push when done.
Don't both edit the same notebook at the same time: notebooks merge badly. Copy it instead
(`02_yourname_experiment.ipynb`).

## 2. Hugging Face: models, datasets, hosting

- [ ] Create an account at <https://huggingface.co/join>.
- [ ] Create an access token: <https://huggingface.co/settings/tokens> → **Create new token** →
      type **Write** → name it `colab`. Copy it (starts with `hf_`).
- [ ] Never paste the token into a notebook cell or commit it. It goes in Colab Secrets (below).

## 3. Google Colab: free GPU

- [ ] Go to <https://colab.research.google.com> and sign in with a Google account.
- [ ] Open the notebook: **File → Open notebook → GitHub tab** → paste the repo URL →
      pick `notebooks/01_baseline_and_finetune.ipynb`.
- [ ] Turn on the GPU: **Runtime → Change runtime type → T4 GPU → Save**.
- [ ] Add your token: click the **🔑 (Secrets)** icon in the left sidebar → **Add new secret** →
      name `HF_TOKEN`, value = your `hf_...` token → turn on **Notebook access**.
- [ ] In cell 3, set `REPO_URL` to the GitHub repo URL (already done if the repo is set up).
- [ ] Save your own copy so your edits persist: **File → Save a copy in Drive**
      (or **Save a copy in GitHub** to commit straight to the repo).

### Free Colab survival tips
- Sessions disconnect after ~90 min idle and have a max runtime (several hours). Keep the tab open.
- The notebook saves checkpoints to Google Drive (cell 5). After a disconnect, re-run cells 1–13 and set `RESUME = True`.
- If you get "cannot connect to GPU", you've hit the daily limit. Try again later, use Kaggle
  (30 free GPU hours/week), or Colab Pro (~$10/month).
- **Runtime → Disconnect and delete runtime** when finished, so you don't waste your GPU quota.

## 4. Local machine (optional)

Training happens on Colab, but locally you can run tests and explore the data:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -q
```

## Day 1 checklist ✅
- [ ] All accounts created, HF token in Colab Secrets
- [ ] Notebook runs through cell 11 (baseline score printed)
- [ ] Stretch: run the full notebook once and get a fine-tuned score
