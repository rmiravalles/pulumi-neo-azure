# Pulumi Neo Azure Demo (Python)

This repo demonstrates how to use **Pulumi Neo + Azure + Python** to:
- Generate infrastructure from natural language
- Deploy to Azure
- Analyze and improve existing infrastructure

## 🚀 Setup

```bash
az login
pulumi login
pulumi stack init dev
pip install -r requirements.txt
```

## ▶️ Run

```bash
pulumi up
```

## 🤖 Using Pulumi Neo

```bash
pulumi neo ask "$(cat prompts/01_generate.txt)"
```

---

## 📂 Structure

- `__main__.py` → main infrastructure
- `components/` → reusable components
- `prompts/` → demo prompts

---

## 🎬 Demo Flow

1. Deploy baseline
2. Generate infra with Neo
3. Refine infra
4. Analyze infra
5. Break and fix
