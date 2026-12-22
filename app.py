import numpy as np
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Petit cadeau de Noël",
    page_icon="🎄",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Style épuré, chaleureux et compatible mode clair / sombre (mobile-first)
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2.5rem;
            max-width: 680px;
        }
        .noel-title {
            text-align: center;
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 0.25rem;
            letter-spacing: -0.02em;
        }
        .noel-subtitle {
            text-align: center;
            opacity: 0.78;
            font-size: 0.98rem;
            margin-bottom: 1.6rem;
        }
        .gift-card {
            padding: 1.25rem 1.35rem;
            border-radius: 16px;
            background: rgba(22, 101, 52, 0.08);
            border: 1px solid rgba(212, 175, 55, 0.42);
            margin-top: 0.9rem;
            margin-bottom: 0.9rem;
            line-height: 1.62;
            font-size: 1.02rem;
        }
        .gift-card h3 {
            margin: 0 0 0.55rem 0;
            font-size: 1.25rem;
        }
        .bonus-card {
            padding: 0.9rem 1.15rem;
            border-radius: 12px;
            background: rgba(244, 211, 94, 0.13);
            border-left: 4px solid #D4AF37;
            margin-top: 0.5rem;
            margin-bottom: 1rem;
            font-size: 0.95rem;
            line-height: 1.55;
        }
        .hint-text {
            text-align: center;
            opacity: 0.65;
            font-size: 0.85rem;
            margin-top: -0.3rem;
            margin-bottom: 0.75rem;
        }
        .signature {
            text-align: right;
            opacity: 0.72;
            font-style: italic;
            font-size: 0.95rem;
            margin-top: 1.2rem;
            padding-right: 0.25rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

MESSAGES = {
    "Priscille": {
        "seed": 11,
        "message": (
            "Je te souhaite un très joyeux Noël et de belles fêtes de fin d'année. "
            "Merci pour la belle énergie et la positivité que tu apportes en classe "
            "depuis le début du semestre. Profite à fond de cette pause bien méritée "
            "avec les tiens, et reviens en forme pour la suite !"
        ),
        "bonus": (
            "Indice de confiance sur le fait que tu gères le reste de l'année : "
            "<strong>99,9&nbsp;%</strong> (les 0,1&nbsp;% restants, c'est juste le "
            "temps d'attente des résultats du premier semestre)."
        ),
    },
    "Aqila": {
        "seed": 22,
        "message": (
            "Je te souhaite un merveilleux Noël, rempli de paix, de joie et de beaux "
            "moments en famille. Merci pour ta curiosité et ta persévérance tout au "
            "long de ce premier semestre à SCITI. Prends le temps de souffler et de "
            "savourer chaque instant de ces fêtes !"
        ),
        "bonus": (
            "Diagnostic de fin de S1&nbsp;2026 : ton modèle personnel est clairement "
            "en <strong>convergence</strong> — zéro surapprentissage, juste du "
            "sérieux et beaucoup de talent."
        ),
    },
    "Claudia": {
        "seed": 33,
        "message": (
            "Je te souhaite un très joyeux Noël et une fin d'année aussi lumineuse "
            "que ta bonne humeur. Merci pour ton sourire et la belle ambiance que tu "
            "contribues à mettre dans la classe. Que ces fêtes t'apportent plein de "
            "douceur, de repos et de réussites pour 2027 !"
        ),
        "bonus": (
            "Résultat du test d'hypothèse de décembre : l'hypothèse H<sub>0</sub> "
            "(«&nbsp;ce premier semestre était tranquille&nbsp;») est rejetée avec une "
            "<strong>p-value &lt; 0,001</strong>. Vive les vacances !"
        ),
    },
    "Géraldine": {
        "seed": 44,
        "message": (
            "Je te souhaite un doux et joyeux Noël ainsi que d'excellentes fêtes. "
            "Merci pour ton calme, ta bienveillance et la constance que tu montres "
            "chaque jour en cours. J'espère que tu pourras bien te reposer et profiter "
            "pleinement de ces précieux moments de fête !"
        ),
        "bonus": (
            "Si on exécutait <code>SELECT * FROM SCITI_2026 WHERE ambiance = 'top'</code>, "
            "ton prénom ressortirait sans surprise dès les premières lignes."
        ),
    },
    "Mabelle": {
        "seed": 55,
        "message": (
            "Je te souhaite un super joyeux Noël et une très belle fin d'année. "
            "Merci pour ta gentillesse, ton esprit d'équipe et la bonne énergie que "
            "tu partages avec tout le groupe. Profite bien de cette pause après "
            "l'intensité du premier semestre, tu l'as largement méritée !"
        ),
        "bonus": (
            "Rappel scientifique indispensable pour les fêtes : la corrélation entre "
            "le repos de Noël et le niveau de motivation à la rentrée est estimée à "
            "<strong>+1,0</strong>."
        ),
    },
}


@st.cache_data
def build_christmas_tree(seed: int) -> go.Figure:
    """Génère un sapin de Noël 3D interactif (spirale, boules, lumières et étoile)."""
    rng = np.random.default_rng(seed)
    fig = go.Figure()

    # Tronc du sapin
    fig.add_trace(
        go.Scatter3d(
            x=[0, 0],
            y=[0, 0],
            z=[-1.0, 0.45],
            mode="lines",
            line=dict(color="#6B4226", width=18),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Feuillage intérieur discret pour donner du volume
    t_inner = np.linspace(0.02, 0.98, 280)
    theta_inner = 2 * np.pi * 11 * t_inner + np.pi / 4
    r_inner = (1.0 - t_inner) * 2.95
    fig.add_trace(
        go.Scatter3d(
            x=r_inner * np.cos(theta_inner),
            y=r_inner * np.sin(theta_inner),
            z=t_inner * 9.8,
            mode="lines",
            line=dict(color="#14532D", width=5),
            opacity=0.65,
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Guirlande verte principale en spirale
    t = np.linspace(0.0, 1.0, 520)
    turns = 9.5
    theta = 2 * np.pi * turns * t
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
            line=dict(color="#22C55E", width=7),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Petites lumières chaudes le long de la spirale
    light_idx = np.linspace(12, len(t) - 18, 48, dtype=int)
    fig.add_trace(
        go.Scatter3d(
            x=x_spiral[light_idx],
            y=y_spiral[light_idx],
            z=z_spiral[light_idx],
            mode="markers",
            marker=dict(
                size=4.2,
                color="#FEF08A",
                opacity=0.92,
            ),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Boules colorées réparties sur la surface conique
    n_ornaments = 42
    t_orn = np.linspace(0.05, 0.91, n_ornaments)
    theta_orn = rng.uniform(0, 2 * np.pi, n_ornaments)
    r_orn = (1.0 - t_orn) * 3.35 + rng.uniform(-0.08, 0.14, n_ornaments)
    x_orn = r_orn * np.cos(theta_orn)
    y_orn = r_orn * np.sin(theta_orn)
    z_orn = t_orn * 10.0 + rng.uniform(-0.12, 0.12, n_ornaments)

    palette = ["#EF4444", "#F59E0B", "#3B82F6", "#EC4899", "#E5E7EB", "#10B981"]
    orn_colors = rng.choice(palette, size=n_ornaments)
    orn_sizes = rng.uniform(7.5, 11.5, size=n_ornaments)

    fig.add_trace(
        go.Scatter3d(
            x=x_orn,
            y=y_orn,
            z=z_orn,
            mode="markers",
            marker=dict(
                size=orn_sizes,
                color=orn_colors,
                opacity=0.96,
                line=dict(color="rgba(255,255,255,0.65)", width=1),
            ),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Étoile dorée 3D au sommet (rayons + cœur lumineux)
    star_z = 10.45
    ray_vectors = [
        (0.0, 0.0, 0.72),
        (0.62, 0.0, 0.18),
        (-0.62, 0.0, 0.18),
        (0.0, 0.62, 0.18),
        (0.0, -0.62, 0.18),
        (0.42, 0.42, -0.45),
        (-0.42, -0.42, -0.45),
        (0.42, -0.42, -0.45),
        (-0.42, 0.42, -0.45),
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
            line=dict(color="#FACC15", width=5),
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
                size=14,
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
        height=430,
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
                eye=dict(x=1.65, y=1.65, z=0.68),
                center=dict(x=0.0, y=0.0, z=-0.04),
            ),
        ),
    )
    return fig


st.markdown('<div class="noel-title">🎄 Petit cadeau de Noël</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="noel-subtitle">Une petite attention pour la classe à SCITI — fin du S1 2026</div>',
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

if prenom:
    st.snow()
    data = MESSAGES[prenom]

    st.markdown(
        f"""
        <div class="gift-card">
            <h3>Joyeux Noël, {prenom} ✨</h3>
            <div>{data["message"]}</div>
        </div>
        <div class="bonus-card">
            📊 <strong>Bonus Data Science :</strong> {data["bonus"]}
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.plotly_chart(
        build_christmas_tree(data["seed"]),
        use_container_width=True,
        config={"displayModeBar": False, "scrollZoom": False},
    )
    st.markdown(
        '<div class="hint-text">Fais glisser le sapin pour le faire tourner en 3D ↻</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="signature">— Jérémie</div>', unsafe_allow_html=True)
