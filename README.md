# 🎄 Petit cadeau de Noël — SCITI 2026

Petite application web interactive réalisée avec **Streamlit**, **NumPy** et **Plotly** comme cadeau de Noël pour les 5 filles de la classe à SCITI (Bénin) : Priscille, Aqila, Claudia, Géraldine et Mabelle.

## Fonctionnalités
- Interface en français, épurée et adaptée au mobile (`layout="centered"`).
- Sélection du prénom dans un menu déroulant.
- Animation `st.snow()` déclenchée à la sélection.
- Message unique et bienveillant + petit bonus humoristique Data Science / fin du S1 2026.
- Sapin de Noël 3D interactif (spirale verte, boules colorées, guirlande lumineuse et étoile dorée au sommet, sans axes visibles).

## Structure du projet
```text
noel-sciti-2026/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Lancer en local
```bash
python -m venv .venv
source .venv/bin/activate  # Sous Windows : .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Déployer sur Streamlit Cloud
1. Pousser ce projet sur un dépôt GitHub public nommé `noel-sciti-2026`.
2. Aller sur [share.streamlit.io](https://share.streamlit.io/) et cliquer sur **Create app**.
3. Sélectionner le dépôt `noel-sciti-2026`, la branche `main` et le fichier `app.py`.
4. Cliquer sur **Deploy** et partager le lien obtenu.
