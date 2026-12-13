import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import streamlit as st

st.set_page_config(page_title="Świąteczna kartka", page_icon="🎄")

# Kontrolki interaktywne
bg_color = st.sidebar.selectbox(
    "Kolor tła",
    ["#2c3b57", "#122657", "#5c1118", "#0f3d2e", "#1b1b2f"],
)
text_color = st.sidebar.color_picker("Kolor napisu", "#f2c929")
greeting = st.sidebar.text_input("Napis na kartce", "Wesołych Świąt!")
snow_count = st.sidebar.slider("Liczba śnieżynek", 10, 120, 45)
seed = st.sidebar.slider("Układ śniegu", 0, 99, 42)
animate = st.sidebar.checkbox("Animuj spadający śnieg")

fig, ax = plt.subplots(figsize=(6, 6), dpi=150)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")

bg = patches.Rectangle((0, 0), 100, 100, facecolor=bg_color, edgecolor="none")
ax.add_patch(bg)

# Śnieg (statyczny lub animowany)
shift = (int(time.time() * 8) % 100) if animate else 0
rng = np.random.default_rng(seed)
snow_x = rng.uniform(3, 97, snow_count)
snow_y = (rng.uniform(15, 95, snow_count) - shift) % 100
snow_s = rng.uniform(4, 28, snow_count)
ax.scatter(
    snow_x, snow_y, s=snow_s,
    color="white", alpha=0.85, edgecolors="none", zorder=1
)

# Worek i prezenty
sack = patches.Ellipse((71, 36), width=36, height=44, angle=-12, facecolor="#9c6336", zorder=2)
ax.add_patch(sack)

sack_top = patches.FancyBboxPatch(
    (67, 54), 14, 6,
    boxstyle="round,pad=0.5,rounding_size=1.5",
    facecolor="#7c4d28", edgecolor="none", zorder=3
)
ax.add_patch(sack_top)

gift_red = patches.Rectangle((71, 4), 11, 10, facecolor="#e03c31", zorder=3)
ax.add_patch(gift_red)
ax.add_patch(patches.Rectangle((75.8, 4), 1.4, 10, facecolor="#f2c929", zorder=4))
ax.add_patch(patches.Rectangle((71, 8.3), 11, 1.4, facecolor="#f2c929", zorder=4))

gift_yellow = patches.Rectangle((83, 4), 9, 8, facecolor="#f2c929", zorder=3)
ax.add_patch(gift_yellow)
ax.add_patch(patches.Rectangle((87, 4), 1.2, 8, facecolor="#e03c31", zorder=4))

ax.add_patch(patches.Rectangle((40, 14), 7, 13, facecolor="#e03c31", zorder=4))
ax.add_patch(patches.Rectangle((53, 14), 7, 13, facecolor="#e03c31", zorder=3))

ax.add_patch(patches.FancyBboxPatch(
    (37, 67.5, 20, 6,
    boxstyle="round,pad=0.3,rounding_size=1.8",
    facecolor="#22252a", zorder=4
))
ax.add_patch(patches.FancyBboxPatch(
    (48.5, 20), 3, 26,
    facecolor="#f7f7f7", zorder=5
))

# Płaszcz i Mikołaj
coat = patches.Polygon(
    [[34, 25], [66, 25], [61, 54], [39, 54]],
    closed=True, facecolor="#e03c31", zorder=4
)
ax.add_patch(coat)

ax.add_patch(patches.Rectangle((33.5, 24), 33, 4, facecolor="#f7f7f7", zorder=5))
ax.add_patch(patches.Rectangle((48.5, 20), 3, 26, facecolor="#f7f7f7", zorder=5))
ax.add_patch(patches.Rectangle((37.5, 32), 25, 4.5, facecolor="#22252a", zorder=6))
ax.add_patch(patches.Rectangle((47.2, 38.2), 5.6, 5.1, fill=False, edgecolor="#f2c929", linewidth=2, zorder=7))

for gy in [40, 44, 48]:
    ax.add_patch(patches.Circle((50, gy), radius=1.1, facecolor="#22252a", zorder=6))

ax.add_patch(patches.Polygon(
    [[39, 52], [32, 47], [34, 42], [40, 46]],
    closed=True, facecolor="#e03c31", zorder=4
))
ax.add_patch(patches.Circle((32, 43.5), radius=3.5, facecolor="#22252a", zorder=5))

ax.add_patch(patches.Polygon(
    [[61, 52], [69, 56], [71, 51], [60, 46]],
    closed=True, facecolor="#e03c31", zorder=4
))
ax.add_patch(patches.Circle((71.5, 53), radius=3.5, facecolor="#22252a", zorder=5))

ax.add_patch(patches.Circle((50, 62), radius=9.5, facecolor="#f5c39b", zorder=6))

beard = patches.Polygon(
    [[38, 62], [62, 62], [63, 52], [56, 45], [44, 45], [37, 52]],
    closed=True, facecolor="#f7f7f7", zorder=7
)
ax.add_patch(beard)

ax.add_patch(patches.Circle((50, 48), radius=8.5, facecolor="#f7f7f7", zorder=7))
ax.add_patch(patches.Circle((41, 55), radius=5.5, facecolor="#f7f7f7", zorder=7))
ax.add_patch(patches.Circle((59, 55), radius=5.5, facecolor="#f7f7f7", zorder=7))

ax.add_patch(patches.Circle((46.5, 63), radius=1.2, facecolor="#22252a", zorder=8))
ax.add_patch(patches.Circle((53.5, 63), radius=1.2, facecolor="#22252a", zorder=8))
ax.add_patch(patches.Circle((50, 60.5), radius=1.6, facecolor="#e5a373", zorder=8))

smile = patches.Arc((50, 58.2), width=5, height=3, angle=0, theta1=190, theta2=350, color="#22252a", linewidth=1.5, zorder=8)
ax.add_patch(smile)

ax.add_patch(patches.Polygon(
    [[38, 69], [62, 69], [52, 85], [52, 85]],
    closed=True, facecolor="#e03c31", zorder=8
))
ax.add_patch(patches.FancyBboxPatch(
    (37, 67.5), 26, 4,
    boxstyle="round,pad=0.3,rounding_size=1.8",
    facecolor="#f7f7f7", zorder=9
))
ax.add_patch(patches.Circle((52, 85.5), radius=3.8, facecolor="#f7f7f7", zorder=9))

# Napis
ax.text(
    50, 92, greeting,
    color=text_color, fontsize=18, fontweight="bold",
    ha="center", va="center", family="DejaVu Sans", zorder=30
)

plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
st.pyplot(fig)
plt.close(fig)

if st.button("Świąteczny efekt"):
    st.snow()

if animate:
    time.sleep(0.2)
    st.rerun()
