import random

import numpy as np
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Petit cadeau de Noël — SCITI 2026",
    page_icon="🎄",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# Style mobile-first + flocons de neige CSS en continu
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 3rem;
            max-width: 700px;
            position: relative;
            z-index: 1;
        }
        /* Flocons en continu (ne bloquent jamais les clics) */
        .snow-container {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            pointer-events: none;
            overflow: hidden;
            z-index: 0;
        }
        .snowflake {
            position: fixed;
            top: -10vh;
            color: rgba(255, 255, 255, 0.75);
            text-shadow: 0 0 6px rgba(186, 230, 253, 0.65);
            user-select: none;
            animation-name: snowfall;
            animation-timing-function: linear;
            animation-iteration-count: infinite;
        }
        @keyframes snowfall {
            0% {
                transform: translateY(-10vh) translateX(0px) rotate(0deg);
                opacity: 0;
            }
            10% {
                opacity: 0.85;
            }
            50% {
                transform: translateY(50vh) translateX(18px) rotate(180deg);
            }
            90% {
                opacity: 0.85;
            }
            100% {
                transform: translateY(112vh) translateX(-14px) rotate(360deg);
                opacity: 0;
            }
        }
        .noel-title {
            text-align: center;
            font-size: 2.05rem;
            font-weight: 700;
            margin-bottom: 0.25rem;
            letter-spacing: -0.02em;
        }
        .noel-subtitle {
            text-align: center;
            opacity: 0.8;
            font-size: 0.98rem;
            margin-bottom: 1.5rem;
        }
        .wrapped-box {
            text-align: center;
            padding: 2rem 1.3rem;
            border-radius: 20px;
            background: linear-gradient(135deg, rgba(220, 38, 38, 0.10), rgba(212, 175, 55, 0.12));
            border: 1.5px dashed rgba(212, 175, 55, 0.65);
            margin: 1rem 0 1.2rem 0;
        }
        .wrapped-emoji {
            font-size: 3.4rem;
            margin-bottom: 0.5rem;
            display: inline-block;
            animation: gentle-bounce 2s ease-in-out infinite;
        }
        @keyframes gentle-bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-7px); }
        }
        .gift-card {
            padding: 1.35rem 1.4rem;
            border-radius: 18px;
            background: rgba(22, 101, 52, 0.08);
            border: 1px solid rgba(212, 175, 55, 0.45);
            margin-top: 0.6rem;
            margin-bottom: 0.95rem;
            line-height: 1.72;
            font-size: 1.0rem;
        }
        .gift-card h3 {
            margin: 0 0 0.7rem 0;
            font-size: 1.28rem;
        }
        .gift-card p {
            margin: 0 0 0.85rem 0;
        }
        .gift-card p:last-child {
            margin-bottom: 0;
        }
        .bonus-card {
            padding: 0.95rem 1.15rem;
            border-radius: 12px;
            background: rgba(244, 211, 94, 0.13);
            border-left: 4px solid #D4AF37;
            margin-top: 0.4rem;
            margin-bottom: 0.9rem;
            font-size: 0.95rem;
            line-height: 1.6;
        }
        .wish-card {
            padding: 1rem 1.2rem;
            border-radius: 14px;
            background: rgba(59, 130, 246, 0.10);
            border: 1px solid rgba(147, 197, 253, 0.5);
            margin-top: 0.6rem;
            font-size: 0.98rem;
            line-height: 1.6;
            text-align: center;
        }
        .code-pill {
            padding: 0.8rem 1rem;
            border-radius: 12px;
            background: rgba(15, 23, 42, 0.07);
            border: 1px solid rgba(148, 163, 184, 0.35);
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
            font-size: 0.86rem;
            overflow-x: auto;
            margin-top: 0.55rem;
            line-height: 1.5;
        }
        .hint-text {
            text-align: center;
            opacity: 0.68;
            font-size: 0.85rem;
            margin-top: -0.25rem;
            margin-bottom: 0.8rem;
        }
        .signature {
            text-align: right;
            opacity: 0.78;
            font-style: italic;
            font-size: 1rem;
            margin-top: 1.5rem;
            padding-right: 0.25rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def render_snowfall() -> None:
    """Affiche une pluie continue de flocons en arrière-plan (CSS pur)."""
    glyphs = ["❄", "❅", "❆", "✦", "•"]
    flakes = []
    # Positions et vitesses déterministes pour éviter le scintillement au rerun
    rng = np.random.default_rng(2026)
    for _ in range(26):
        left = rng.uniform(1, 98)
        size = rng.uniform(0.7, 1.55)
        duration = rng.uniform(8.5, 19.0)
        delay = -rng.uniform(0, 18.0)
        glyph = glyphs[int(rng.integers(0, len(glyphs)))]
        flakes.append(
            f'<span class="snowflake" style="left:{left:.1f}vw;'
            f'font-size:{size:.2f}rem;animation-duration:{duration:.1f}s;'
            f'animation-delay:{delay:.1f}s;">{glyph}</span>'
        )
    st.markdown(f'<div class="snow-container">{"".join(flakes)}</div>', unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Données personnalisées (thèmes : Statistique, SQL, R et Analyse)
# ---------------------------------------------------------------------------
MESSAGES = {
    "Priscille": {
        "seed": 11,
        "badge": "Énergie & bonne humeur",
        "paragraphs": [
            (
                "Ce premier semestre 2026 à SCITI est passé à une vitesse folle — entre "
                "les séries de statistiques, les requêtes SQL qui oublient un <code>WHERE</code>, "
                "les scripts R qui râlent pour une parenthèse et les journées bien remplies. "
                "Et honnêtement, tu as été l'une de celles qui ont rendu tout ça beaucoup "
                "plus léger et agréable à vivre au quotidien."
            ),
            (
                "Merci pour ta belle énergie, ta présence chaleureuse et la manière dont "
                "tu gardes toujours le sourire même quand les séances deviennent intenses. "
                "Dans une promo, ce genre de positivité change vraiment l'atmosphère "
                "pour tout le monde."
            ),
            (
                "Pour ce Noël, je te souhaite de vrais moments de repos, des fous rires "
                "avec tes proches, de bons plats de fête et une année 2027 pleine de "
                "réussites, de sérénité et de belles surprises. Profite à fond de cette "
                "pause, tu l'as largement méritée !"
            ),
        ],
        "bonus_title": "Clin d'œil Statistique & R",
        "bonus_text": (
            "Si on faisait un <code>summary(priscille_S1_2026)</code>, la moyenne de "
            "bonne humeur serait tout en haut, avec une variance proche de zéro."
        ),
        "code_snippet": (
            "library(dplyr)\n"
            "sciti_2026 |>\n"
            "  filter(prenom == \"Priscille\") |>\n"
            "  summarise(energie = \"max\", pause_noel = TRUE)"
        ),
        "metrics": [
            ("Bonne humeur", "99 %", 0.99),
            ("Résistance aux partiels S1", "95 %", 0.95),
            ("Chances de cartonner en 2027", "100 %", 1.00),
        ],
        "secret": (
            "Petit rappel secret pour les vacances : tu as le droit officiel de fermer "
            "RStudio pendant au moins quelques jours sans culpabiliser. Aucune boucle "
            "<code>for</code> ne t'en voudra !"
        ),
    },
    "Aqila": {
        "seed": 22,
        "badge": "Curiosité & persévérance",
        "paragraphs": [
            (
                "Voilà déjà la fin de ce premier semestre 2026 à SCITI ! Entre les cours "
                "de stats, les jointures SQL à ne pas mélanger et les exercices sur R, "
                "on a tous eu droit à notre lot de défis. Mais ce qui frappe chez toi, "
                "c'est ta curiosité et ton sérieux : tu ne lâches rien."
            ),
            (
                "Merci pour la constance et la belle attitude que tu apportes en classe. "
                "Voir des personnes appliquées, calmes et toujours prêtes à avancer donne "
                "envie à tout le groupe de se dépasser aussi."
            ),
            (
                "Je te souhaite un très joyeux Noël rempli de paix, de douceur et de "
                "beaux moments en famille. Recharge bien les batteries pendant les fêtes, "
                "et que 2027 t'apporte autant de réussites que de beaux sourires !"
            ),
        ],
        "bonus_title": "Clin d'œil SQL & Statistique",
        "bonus_text": (
            "Même avec un <code>INNER JOIN</code> strict sur les critères "
            "<em>persévérance</em> et <em>sympathie</em>, ton prénom sort toujours "
            "dans le résultat — intervalle de confiance à 99,9&nbsp;% !"
        ),
        "code_snippet": (
            "SELECT prenom, perseverance, ambiance\n"
            "FROM sciti_2026\n"
            "WHERE prenom = 'Aqila'\n"
            "HAVING niveau_reussite_2027 = 'ELEVE';"
        ),
        "metrics": [
            ("Persévérance", "99 %", 0.99),
            ("Précision des requêtes SQL", "94 %", 0.94),
            ("Énergie prête pour 2027", "100 %", 1.00),
        ],
        "secret": (
            "Note confidentielle : pendant Noël, le seul <code>SELECT *</code> autorisé "
            "c'est celui qui va directement dans la marmite de fête !"
        ),
    },
    "Claudia": {
        "seed": 33,
        "badge": "Reine de l'Analyse & du calcul diff",
        "paragraphs": [
            (
                "On arrive au bout de ce premier semestre 2026 à SCITI — et franchement, "
                "entre les tableaux de statistiques, le SQL, R et surtout l'Analyse, on "
                "peut être fiers du chemin parcouru. Et toi, on va être honnête : quand "
                "le tableau se remplit de dérivées et de calcul différentiel, tu gardes "
                "une aisance impressionnante !"
            ),
            (
                "Merci pour ton sourire, ta bonne humeur et la super ambiance que tu "
                "apportes à la classe. C'est tellement chouette de partager ce semestre "
                "avec quelqu'un qui sait être à la fois aussi forte en Analyse qu'aussi "
                "simple et agréable au quotidien."
            ),
            (
                "Pour Noël, je te souhaite de vraies vacances bien douces, sans limite à "
                "calculer ni dérivée partielle à vérifier — juste de la joie, du repos "
                "et des moments précieux avec tes proches. Que 2027 continue sur une "
                "courbe strictement croissante pour toi !"
            ),
        ],
        "bonus_title": "Clin d'œil Analyse & Calcul différentiel",
        "bonus_text": (
            "Théorème certifié de décembre 2026 : ta bonne humeur est une fonction "
            "<strong>continue</strong> et <strong>dérivable</strong> partout, avec "
            "f&prime;(x) &gt; 0 sur tout le semestre — et son maximum global arrive "
            "pendant les vacances de Noël."
        ),
        "code_snippet": (
            "Soit f(t) = ton moral pendant l'année :\n"
            "  lim (t -> Noel) f(t) = +infini\n"
            "  df/dt > 0  (aucune discontinuité détectée)"
        ),
        "metrics": [
            ("Maîtrise du calcul différentiel", "99 %", 0.99),
            ("Bonne humeur continue", "97 %", 0.97),
            ("Repos mérité à Noël", "100 %", 1.00),
        ],
        "secret": (
            "Message secret garanti sans démonstration : même le théorème des "
            "accroissements finis est d'accord pour dire qu'entre le début du S1 et "
            "aujourd'hui, tu as brillamment assuré !"
        ),
    },
    "Géraldine": {
        "seed": 44,
        "badge": "Calme & fiabilité",
        "paragraphs": [
            (
                "Ce premier semestre 2026 à SCITI nous aura bien occupés : entre les "
                "calculs de statistiques, les requêtes SQL à déboguer et les scripts R "
                "qui demandent de la patience, chaque semaine avait son défi. Et à travers "
                "tout ça, tu as toujours gardé une présence calme, posée et rassurante."
            ),
            (
                "Merci pour ta gentillesse, ton sérieux et l'attention que tu portes aux "
                "autres. Avoir quelqu'un d'aussi fiable et bienveillant dans la classe, "
                "ça fait toute la différence dans l'équilibre du groupe."
            ),
            (
                "Je te souhaite un très doux et joyeux Noël, entourée de ceux que tu "
                "aimes. Prends le temps de déconnecter, de profiter des petites joies des "
                "fêtes, et que l'année 2027 t'ouvre plein de belles portes !"
            ),
        ],
        "bonus_title": "Clin d'œil SQL & R",
        "bonus_text": (
            "Si notre classe était un script R bien écrit avec le <code>tidyverse</code>, "
            "tu serais ce bloc de code propre, clair et sans jamais un seul warning."
        ),
        "code_snippet": (
            "SELECT *\n"
            "FROM sciti_2026\n"
            "WHERE ambiance = 'top'\n"
            "  AND bienveillance = TRUE\n"
            "ORDER BY serenite DESC;"
        ),
        "metrics": [
            ("Sérénité en classe", "98 %", 0.98),
            ("Qualité du code R / SQL", "95 %", 0.95),
            ("Bonheur prévu pour 2027", "100 %", 1.00),
        ],
        "secret": (
            "Petit secret de fin d'année : zéro erreur SQL à signaler chez toi — "
            "juste un grand <code>COMMIT</code> de bonne humeur avant les vacances !"
        ),
    },
    "Mabelle": {
        "seed": 55,
        "badge": "Entraide & soleil",
        "paragraphs": [
            (
                "Et voilà, le premier semestre 2026 à SCITI touche à sa fin ! Entre les "
                "séances de statistiques, les tables SQL qui finissent par obéir et les "
                "graphiques R qu'on ajuste au pixel près, on a partagé un sacré parcours. "
                "Et toi, tu as toujours su y ajouter ta touche de chaleur et de bonne humeur."
            ),
            (
                "Merci pour ta gentillesse, ton esprit d'équipe et l'énergie positive que "
                "tu diffuses naturellement autour de toi. Ça rend les journées de cours "
                "franchement plus sympas et plus légères pour tout le monde."
            ),
            (
                "Pour Noël, je te souhaite une avalanche de rires, de repos bien mérité "
                "et de moments magiques avec ta famille et tes amis. Que 2027 soit une "
                "année lumineuse, pleine de réussite et de jolis projets !"
            ),
        ],
        "bonus_title": "Clin d'œil Statistique & R",
        "bonus_text": (
            "Rappel scientifique officiel : la corrélation entre ton arrivée en cours "
            "et la hausse de la bonne ambiance est strictement positive — et "
            "<code>install.packages(\"bonheur\")</code> est déjà chargé chez toi !"
        ),
        "code_snippet": (
            "cor(bonne_humeur_mabelle, ambiance_classe)\n"
            "# [1] +0.99  (p-value < 0.001, hautement significatif)\n"
            "mean(souvenirs_S1_2026, na.rm = TRUE)  # Excellent !"
        ),
        "metrics": [
            ("Esprit d'équipe", "99 %", 0.99),
            ("Corrélation avec la joie", "+0.99", 0.99),
            ("Vacances bien méritées", "100 %", 1.00),
        ],
        "secret": (
            "Confidence exclusive : pour calculer le niveau de repos recommandé pendant "
            "Noël, la seule bonne formule statistique c'est <em>maximum + 1</em> !"
        ),
    },
}

WISHES_2027 = [
    "Que 2027 t'apporte des scripts R qui tournent du premier coup sans la moindre erreur rouge !",
    "Une année remplie de paix, de fous rires et de belles victoires à SCITI.",
    "Que toutes tes requêtes SQL retournent exactement les bonnes lignes dès le premier essai.",
    "Beaucoup de sérénité, de santé et de belles rencontres pour cette nouvelle année.",
    "Que ta moyenne en 2027 fasse pâlir d'envie toutes les courbes de Gauss.",
    "Des vacances si reposantes que même les partiels de janvier te sembleront tout doux.",
    "Que chaque défi de 2027 se transforme en belle fierté pour toi et tes proches.",
]


# ---------------------------------------------------------------------------
# Sapin de Noël 3D interactif (avec cadeaux au pied et neige 3D)
# ---------------------------------------------------------------------------
def _add_gift_box(
    fig: go.Figure,
    cx: float,
    cy: float,
    size: float,
    box_color: str,
    ribbon_color: str,
) -> None:
    """Ajoute un petit paquet cadeau 3D coloré avec son ruban doré au pied du sapin."""
    h = size * 0.85
    x0, x1 = cx - size / 2, cx + size / 2
    y0, y1 = cy - size / 2, cy + size / 2
    z0, z1 = -1.0, -1.0 + h

    vx = [x0, x1, x1, x0, x0, x1, x1, x0]
    vy = [y0, y0, y1, y1, y0, y0, y1, y1]
    vz = [z0, z0, z0, z0, z1, z1, z1, z1]

    i = [7, 0, 0, 0, 4, 4, 6, 6, 4, 0, 3, 2]
    j = [3, 4, 1, 2, 5, 6, 5, 2, 0, 1, 6, 3]
    k = [0, 7, 2, 3, 6, 7, 1, 1, 5, 5, 7, 6]

    fig.add_trace(
        go.Mesh3d(
            x=vx,
            y=vy,
            z=vz,
            i=i,
            j=j,
            k=k,
            color=box_color,
            opacity=0.96,
            flatshading=True,
            hoverinfo="skip",
            showlegend=False,
        )
    )
    # Ruban en croix sur le dessus et les côtés
    fig.add_trace(
        go.Scatter3d(
            x=[cx, cx, cx, cx, None, x0, x1, x1, x0],
            y=[y0, y0, y1, y1, None, cy, cy, cy, cy],
            z=[z0, z1, z1, z0, None, z0, z1, z1, z0],
            mode="lines",
            line=dict(color=ribbon_color, width=4),
            hoverinfo="skip",
            showlegend=False,
        )
    )


@st.cache_data
def build_christmas_tree(seed: int) -> go.Figure:
    """Génère un sapin 3D festif : spirales, boules, lumières, cadeaux et neige 3D."""
    rng = np.random.default_rng(seed)
    fig = go.Figure()

    # Tronc du sapin
    fig.add_trace(
        go.Scatter3d(
            x=[0, 0],
            y=[0, 0],
            z=[-1.0, 0.55],
            mode="lines",
            line=dict(color="#6B4226", width=18),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Paquets cadeaux 3D au pied du sapin
    _add_gift_box(fig, -1.55, -1.05, 1.05, "#DC2626", "#FDE047")
    _add_gift_box(fig, 1.35, -1.25, 0.92, "#2563EB", "#F8FAFC")
    _add_gift_box(fig, 0.95, 1.45, 0.98, "#D97706", "#FEF08A")
    _add_gift_box(fig, -1.15, 1.35, 0.78, "#9333EA", "#FDE047")

    # Feuillage intérieur foncé pour le volume
    t_inner = np.linspace(0.02, 0.98, 300)
    theta_inner = 2 * np.pi * 11 * t_inner + np.pi / 4
    r_inner = (1.0 - t_inner) * 2.95
    fig.add_trace(
        go.Scatter3d(
            x=r_inner * np.cos(theta_inner),
            y=r_inner * np.sin(theta_inner),
            z=t_inner * 9.8,
            mode="lines",
            line=dict(color="#14532D", width=5),
            opacity=0.68,
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Guirlande verte principale en spirale
    t = np.linspace(0.0, 1.0, 560)
    theta = 2 * np.pi * 9.5 * t
    radius = (1.0 - t) * 3.35
    x_spiral = radius * np.cos(theta)
    y_spiral = radius * np.sin(theta)
    z_spiral = t * 10.0

    fig.add_trace(
        go.Scatter3d(
            x=x_spiral,
            y=y_spiral,
            z=z_spiral,
            mode="lines",
            line=dict(color="#22C55E", width=7.5),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Lumières chaudes scintillantes
    light_idx = np.linspace(12, len(t) - 18, 56, dtype=int)
    fig.add_trace(
        go.Scatter3d(
            x=x_spiral[light_idx],
            y=y_spiral[light_idx],
            z=z_spiral[light_idx],
            mode="markers",
            marker=dict(size=4.4, color="#FEF08A", opacity=0.94),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Boules colorées
    n_ornaments = 48
    t_orn = np.linspace(0.05, 0.91, n_ornaments)
    theta_orn = rng.uniform(0, 2 * np.pi, n_ornaments)
    r_orn = (1.0 - t_orn) * 3.35 + rng.uniform(-0.08, 0.14, n_ornaments)
    palette = ["#EF4444", "#F59E0B", "#3B82F6", "#EC4899", "#E5E7EB", "#10B981"]

    fig.add_trace(
        go.Scatter3d(
            x=r_orn * np.cos(theta_orn),
            y=r_orn * np.sin(theta_orn),
            z=t_orn * 10.0 + rng.uniform(-0.12, 0.12, n_ornaments),
            mode="markers",
            marker=dict(
                size=rng.uniform(7.5, 11.8, size=n_ornaments),
                color=rng.choice(palette, size=n_ornaments),
                opacity=0.97,
                line=dict(color="rgba(255,255,255,0.7)", width=1),
            ),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Flocons de neige 3D flottant autour du sapin
    n_snow = 65
    fig.add_trace(
        go.Scatter3d(
            x=rng.uniform(-4.6, 4.6, n_snow),
            y=rng.uniform(-4.6, 4.6, n_snow),
            z=rng.uniform(-0.8, 11.4, n_snow),
            mode="markers",
            marker=dict(
                size=rng.uniform(2.5, 4.8, n_snow),
                color="#FFFFFF",
                opacity=0.72,
            ),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Étoile dorée 3D au sommet
    star_z = 10.45
    ray_vectors = [
        (0.0, 0.0, 0.78),
        (0.66, 0.0, 0.2),
        (-0.66, 0.0, 0.2),
        (0.0, 0.66, 0.2),
        (0.0, -0.66, 0.2),
        (0.45, 0.45, -0.45),
        (-0.45, -0.45, -0.45),
        (0.45, -0.45, -0.45),
        (-0.45, 0.45, -0.45),
    ]
    sx, sy, sz = [], [], []
    for dx, dy, dz in ray_vectors:
        sx.extend([0.0, dx, None])
        sy.extend([0.0, dy, None])
        sz.extend([star_z, star_z + dz, None])

    fig.add_trace(
        go.Scatter3d(
            x=sx,
            y=sy,
            z=sz,
            mode="lines",
            line=dict(color="#FACC15", width=5.5),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    fig.add_trace(
        go.Scatter3d(
            x=[0.0],
            y=[0.0],
            z=[star_z],
            mode="markers",
            marker=dict(
                size=15,
                color="#FFD700",
                symbol="diamond",
                line=dict(color="#FEF9C3", width=2),
            ),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    hidden_axis = dict(
        visible=False,
        showgrid=False,
        showline=False,
        zeroline=False,
        showbackground=False,
        showticklabels=False,
        title="",
    )

    fig.update_layout(
        height=440,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
        scene=dict(
            xaxis=hidden_axis,
            yaxis=hidden_axis,
            zaxis=hidden_axis,
            bgcolor="rgba(0,0,0,0)",
            aspectmode="data",
            camera=dict(
                eye=dict(x=1.68, y=1.68, z=0.62),
                center=dict(x=0.0, y=0.0, z=-0.05),
            ),
        ),
    )
    return fig


# ---------------------------------------------------------------------------
# Interface principale
# ---------------------------------------------------------------------------
render_snowfall()

st.markdown('<div class="noel-title">🎄 Petit cadeau de Noël</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="noel-subtitle">Une surprise interactive pour la classe à SCITI — fin du S1 2026</div>',
    unsafe_allow_html=True,
)

prenoms = list(MESSAGES.keys())
param_prenom = st.query_params.get("prenom", "")
default_index = prenoms.index(param_prenom) if param_prenom in prenoms else None

prenom = st.selectbox(
    "Choisis ton prénom :",
    options=prenoms,
    index=default_index,
    placeholder="Sélectionne ton prénom…",
)

# Réinitialise le déballage si on change de prénom
if st.session_state.get("active_prenom") != prenom:
    st.session_state["active_prenom"] = prenom
    st.session_state["gift_opened"] = False
    st.session_state["current_wish"] = None
    st.session_state["wish_count"] = 0

if prenom:
    data = MESSAGES[prenom]

    if not st.session_state["gift_opened"]:
        st.markdown(
            f"""
            <div class="wrapped-box">
                <div class="wrapped-emoji">🎁</div>
                <h3 style="margin:0.2rem 0 0.5rem 0;">Un cadeau t'attend, {prenom} !</h3>
                <p style="opacity:0.8; margin:0;">
                    Appuie sur le bouton ci-dessous pour déballer ta surprise de Noël…
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🎁 Ouvrir mon cadeau", use_container_width=True, type="primary"):
                st.session_state["gift_opened"] = True
                st.rerun()
    else:
        if not st.session_state.get("snow_played_for") == prenom:
            st.snow()
            st.session_state["snow_played_for"] = prenom

        tab_letter, tab_profile, tab_tree = st.tabs(
            ["💌 Ta lettre", "📊 Ton profil S1", "🎄 Ton sapin 3D"]
        )

        with tab_letter:
            paragraphs_html = "".join(f"<p>{p}</p>" for p in data["paragraphs"])
            st.markdown(
                f"""
                <div class="gift-card">
                    <h3>Joyeux Noël, {prenom} ✨</h3>
                    {paragraphs_html}
                </div>
                <div class="bonus-card">
                    <strong>{data["bonus_title"]} :</strong> {data["bonus_text"]}
                </div>
                """,
                unsafe_allow_html=True,
            )

            with st.expander("🔒 Message secret (à ouvrir seulement si tu as souri)"):
                st.write(data["secret"], unsafe_allow_html=True)

        with tab_profile:
            st.caption(f"Spécialité de la carte : **{data['badge']}**")
            cols = st.columns(3)
            for col, (label, value, _pct) in zip(cols, data["metrics"]):
                col.metric(label, value)

            st.write("")
            for label, value, pct in data["metrics"]:
                st.write(f"**{label}** — {value}")
                st.progress(pct)

            st.markdown(
                f'<div class="code-pill"><pre style="margin:0;white-space:pre-wrap;">{data["code_snippet"]}</pre></div>',
                unsafe_allow_html=True,
            )

        with tab_tree:
            st.plotly_chart(
                build_christmas_tree(data["seed"]),
                use_container_width=True,
                config={"displayModeBar": False, "scrollZoom": False},
            )
            st.markdown(
                '<div class="hint-text">Fais glisser le sapin pour le faire tourner en 3D et découvrir les cadeaux au pied ↻</div>',
                unsafe_allow_html=True,
            )

        # Zone de surprises interactive
        st.write("")
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if st.button("✨ Tirer un vœu 2027", use_container_width=True):
                choices = [w for w in WISHES_2027 if w != st.session_state["current_wish"]]
                st.session_state["current_wish"] = random.choice(choices)
                st.session_state["wish_count"] += 1
                if st.session_state["wish_count"] == 1:
                    st.balloons()
        with btn_col2:
            if st.button("❄️ Encore de la neige !", use_container_width=True):
                st.snow()

        if st.session_state["current_wish"]:
            st.markdown(
                f'<div class="wish-card">🌟 <strong>Vœu surprise pour 2027 :</strong><br>{st.session_state["current_wish"]}</div>',
                unsafe_allow_html=True,
            )

        st.markdown('<div class="signature">— Jérémie</div>', unsafe_allow_html=True)

        # Petit lien discret pour rejouer le déballage
        st.write("")
        c_left, c_mid, c_right = st.columns([1.2, 1.6, 1.2])
        with c_mid:
            if st.button("🔄 Refermer le cadeau", use_container_width=True):
                st.session_state["gift_opened"] = False
                st.session_state["snow_played_for"] = None
                st.rerun()
