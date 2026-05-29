import streamlit as st

st.set_page_config(
    page_title="Pal Hambre — Carta",
    page_icon="🧇",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.header-box {
    background: #1C1208;
    border-radius: 16px;
    padding: 2rem 1.5rem 1.5rem;
    text-align: center;
    margin-bottom: 1.5rem;
    border: 1.5px dashed #D4860A;
}
.brand-name {
    font-family: 'Playfair Display', serif;
    font-size: 3rem;
    font-weight: 700;
    color: #FFFEF9;
    letter-spacing: -1px;
    line-height: 1;
}
.brand-name span { color: #D4860A; }
.tagline {
    font-size: 0.75rem;
    letter-spacing: 3px;
    color: #9A8060;
    text-transform: uppercase;
    margin-top: 0.4rem;
    font-weight: 300;
}
.porciones-bar {
    background: #FAEBD7;
    border-radius: 10px;
    padding: 0.6rem 1rem;
    text-align: center;
    margin-bottom: 1.5rem;
    font-size: 0.78rem;
    color: #8B5503;
    font-weight: 500;
}
.section-title {
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    margin: 1.5rem 0 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.75rem;
}
.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    opacity: 0.15;
    background: currentColor;
}
.salado-title { color: #1A6B5A; }
.dulce-title { color: #C94F6D; }
.beb-title { color: #8B5503; }

.item-card {
    background: #FFFEF9;
    border: 1px solid rgba(28,18,8,0.08);
    border-radius: 12px;
    padding: 1rem 1.1rem;
    margin-bottom: 0.6rem;
}
.item-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #1C1208;
}
.item-desc {
    font-size: 0.8rem;
    color: #9A8060;
    margin-top: 3px;
    font-weight: 300;
}
.prices-row {
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
    margin-top: 0.6rem;
}
.pc-sal {
    background: #E0F2EC;
    color: #1A6B5A;
    font-size: 0.72rem;
    font-weight: 500;
    padding: 3px 9px;
    border-radius: 6px;
}
.pc-dul {
    background: #FCEEF2;
    color: #C94F6D;
    font-size: 0.72rem;
    font-weight: 500;
    padding: 3px 9px;
    border-radius: 6px;
}
.bev-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-bottom: 0.5rem;
}
.bev-item {
    background: #F5E6CC;
    border-radius: 10px;
    padding: 10px 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.bev-item-full {
    background: #F5E6CC;
    border-radius: 10px;
    padding: 10px 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
}
.bev-name { font-size: 0.85rem; font-weight: 500; color: #1C1208; }
.bev-price { font-size: 0.85rem; font-weight: 500; color: #8B5503; }
.bev-sub { font-size: 0.65rem; color: #9A8060; letter-spacing: 1px; text-transform: uppercase; margin: 0.5rem 0 0.3rem; }
.combo-box {
    background: #1C1208;
    border-radius: 14px;
    padding: 1.2rem 1.5rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 1.5rem;
}
.combo-label {
    font-family: 'Playfair Display', serif;
    font-size: 1rem;
    font-weight: 700;
    color: #FFFEF9;
}
.combo-sub { font-size: 0.73rem; color: #9A8060; margin-top: 3px; }
.combo-price {
    font-family: 'Playfair Display', serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: #D4860A;
}
.footer-text {
    text-align: center;
    font-size: 0.72rem;
    color: #9A8060;
    letter-spacing: 1px;
    margin-top: 1.5rem;
    padding-top: 1rem;
    border-top: 1px solid rgba(28,18,8,0.08);
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="header-box">
  <div style="font-size:2.2rem;margin-bottom:0.3rem;">🧇</div>
  <div class="brand-name">Pal <span>Hambre</span></div>
  <div class="tagline">Waffles artesanales · dulces & salados</div>
</div>
""", unsafe_allow_html=True)

# PORCIONES
st.markdown("""
<div class="porciones-bar">
  Porciones &nbsp;·&nbsp;
  <b>1/4</b> &nbsp;|&nbsp; <b>1/2</b> &nbsp;|&nbsp; <b>3/4</b> &nbsp;|&nbsp; <b>completo</b>
  &nbsp;— el waffle es redondo, tu eliges cuantas porciones
</div>
""", unsafe_allow_html=True)

# SALADOS
st.markdown('<div class="section-title salado-title">Salados</div>', unsafe_allow_html=True)

st.markdown("""
<div class="item-card">
  <div class="item-name">Clasico salado</div>
  <div class="item-desc">Jamon + queso mozzarella · miel o chipotle a eleccion</div>
  <div class="prices-row">
    <span class="pc-sal">1 pc  $3.000</span>
    <span class="pc-sal">2 pc  $5.000</span>
    <span class="pc-sal">3 pc  $7.000</span>
    <span class="pc-sal">4 pc  $9.000</span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="item-card">
  <div class="item-name">Guaca-Bacon</div>
  <div class="item-desc">Guacamole + tocineta ahumada · miel a eleccion</div>
  <div class="prices-row">
    <span class="pc-sal">1 pc  $3.000</span>
    <span class="pc-sal">2 pc  $5.000</span>
    <span class="pc-sal">3 pc  $7.000</span>
    <span class="pc-sal">4 pc  $9.000</span>
  </div>
</div>
""", unsafe_allow_html=True)

# DULCES
st.markdown('<div class="section-title dulce-title">Dulces</div>', unsafe_allow_html=True)

st.markdown("""
<div class="item-card">
  <div class="item-name">Cheesecake</div>
  <div class="item-desc">Queso crema + mermelada + galleta</div>
  <div class="prices-row">
    <span class="pc-dul">1 pc  $2.000</span>
    <span class="pc-dul">2 pc  $4.000</span>
    <span class="pc-dul">3 pc  $6.000</span>
    <span class="pc-dul">4 pc  $8.000</span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="item-card">
  <div class="item-name">Caribeño</div>
  <div class="item-desc">Arequipe + banano + queso mozzarella</div>
  <div class="prices-row">
    <span class="pc-dul">1 pc  $2.000</span>
    <span class="pc-dul">2 pc  $4.000</span>
    <span class="pc-dul">3 pc  $6.000</span>
    <span class="pc-dul">4 pc  $8.000</span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="item-card">
  <div class="item-name">Nutella fresa</div>
  <div class="item-desc">Crema de avellanas + fresas frescas</div>
  <div class="prices-row">
    <span class="pc-dul">1 pc  $2.000</span>
    <span class="pc-dul">2 pc  $4.000</span>
    <span class="pc-dul">3 pc  $6.000</span>
    <span class="pc-dul">4 pc  $8.000</span>
  </div>
</div>
""", unsafe_allow_html=True)

# BEBIDAS
st.markdown('<div class="section-title beb-title">Bebidas</div>', unsafe_allow_html=True)

st.markdown("""
<div class="bev-sub">Calientes</div>
<div class="bev-grid">
  <div class="bev-item"><span class="bev-name">Chocolate</span><span class="bev-price">$2.000</span></div>
  <div class="bev-item"><span class="bev-name">Tinto</span><span class="bev-price">$1.500</span></div>
</div>
<div class="bev-item-full"><span class="bev-name">Aromatica / te</span><span class="bev-price">$1.500</span></div>
<div class="bev-sub">Frias</div>
<div class="bev-item-full"><span class="bev-name">Jugo del dia</span><span class="bev-price">$2.000</span></div>
""", unsafe_allow_html=True)

# COMBO
st.markdown("""
<div class="combo-box">
  <div>
    <div class="combo-label">Combo waffle + bebida</div>
    <div class="combo-sub">Pide los dos y ahorra</div>
  </div>
  <div class="combo-price">desde $7.500</div>
</div>
""", unsafe_allow_html=True)

# FOOTER
st.markdown("""
<div class="footer-text">
  Azucar · endulzante · servilletas incluidos · hecho con amor
</div>
""", unsafe_allow_html=True)
