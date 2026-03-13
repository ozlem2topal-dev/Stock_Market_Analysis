import streamlit as st
import yfinance as yf
import plotly.express as px
from datetime import datetime, timedelta

st.title("📈 Hisse Senedi Analizi")

# Kullanım kılavuzu
with st.expander("📖 Nasıl Kullanılır? (Tıklayın)", expanded=True):
    st.markdown("""
    ### Arama kutusuna şunları yazabilirsiniz:
    
    **🇺🇸 Amerikan Hisseleri:** `AAPL`, `MSFT`, `GOOGL`, `TSLA`, `NVDA`
    
    **🇹🇷 Türk Hisseleri:** `THYAO.IS`, `GARAN.IS`, `EREGL.IS`, `ASELS.IS` (**.IS** eklemeyi unutmayın!)
    
    **🌍 Diğer:** `BTC-USD` (Bitcoin), `^XU100.IS` (BIST 100), `SHEL.L` (Londra)
    
    > ✅ Harfler büyük-küçük duyarlı değil, otomatik düzeltilir.
    > ❌ Geçersiz sembol yazarsanız hata mesajı alırsınız.
    """)

with st.sidebar:
    sembol = st.text_input("Hisse Sembolü", "AAPL").upper()
    gun = st.slider("Gün Sayısı", 30, 365, 365)

try:
  
    bitis = datetime.now()
    baslangic = bitis - timedelta(days=gun)
    df = yf.download(sembol, start=baslangic, end=bitis, progress=False)
    
    # MultiIndex'i düzelt
    df.columns = df.columns.droplevel(1)
    df.reset_index(inplace=True)
    
    if df.empty:
        st.error(f"❌ '{sembol}' bulunamadı! Lütfen geçerli bir sembol girin.")
        st.info("💡 Örnekler: AAPL, THYAO.IS, BTC-USD")
    else:
        # Grafik
        fig = px.line(df, x='Date', y='Close', title=f'{sembol} - {gun} Günlük Grafik')
        st.plotly_chart(fig)
        
        # Son fiyat
        st.metric("Son Fiyat", f"${df['Close'].iloc[-1]:.2f}")
        
except Exception as e:
    st.error(f"❌ Hata: {e}")
    st.info("💡 Geçerli bir sembol yazdığınızdan emin olun. Örnek: AAPL, THYAO.IS, BTC-USD")