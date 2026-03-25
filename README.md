# 📚 DS Interview Vault

A clean, searchable web app to browse Data Science & Software Engineering interview questions from top companies — built with **Flask** and vanilla JavaScript.

---

## ✨ Features

- 🏢 Browse questions by **Company → Role → Year**
- 🔍 **Search/filter** across questions and answers
- 📖 Collapsible Q&A cards with styled UI
- 🗂️ Easy to extend — just edit `questions.txt`

---

## 🗂️ Project Structure

```
ds-interview-vault/
├── app.py              # Flask backend + question parser
├── questions.txt       # Question bank (Markdown-style format)
├── templates/
│   └── index.html      # Frontend UI
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/ds-interview-vault.git
cd ds-interview-vault
```

### 2. Install dependencies

```bash
pip install flask
```

### 3. Run the app

```bash
python app.py
```

Open your browser at **http://127.0.0.1:5000**

---

## 📝 Adding Questions

Edit `questions.txt` in this format:

```
## 1. Company Name
### Role Name
#### 2024 Interview Questions
- Your question here?
Answer: Your answer here.
```

No code changes needed — the parser picks it up automatically.

---

## 🛠️ Tech Stack

| Layer    | Technology              |
|----------|-------------------------|
| Backend  | Python, Flask           |
| Frontend | HTML, CSS, JavaScript   |
| Data     | Plain text (`questions.txt`) |

---

## 📌 Companies Included (Sample)

- NVIDIA
- Google
- Accenture
- Infosys
- Meta, Amazon, Netflix, Uber *(extendable)*

---

## 🤝 Contributing

1. Fork this repo
2. Add your questions to `questions.txt`
3. Open a Pull Request

---

## 📄 License

MIT License — free to use and modify.
