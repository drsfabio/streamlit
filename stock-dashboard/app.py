import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from datetime import datetime, timedelta
import numpy as np

# Configuração da página para layout wide (ideal para Power BI)
st.set_page_config(
    page_title="Dashboard de Análise de Ações",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para melhorar a aparência no Power BI
st.markdown("""
<style>
    /* Remove padding extra */
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    
    /* Melhora aparência das métricas */
    [data-testid="metric-container"] {
        background-color: #f0f2f6;
        border: 1px solid #d1d5db;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }
    
    /* Remove elementos desnecessários para embed */
    .stDeployButton {
        display: none;
    }
    
    /* Ajusta sidebar */
    .css-1d391kg {
        padding-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.title("📈 Dashboard de Análise de Ações")

# SIDEBAR - Inputs do usuário
st.sidebar.header("⚙️ Configurações")

# Input para ticker da ação
ticker = st.sidebar.text_input(
    "Ticker da Ação:",
    value="PETR4.SA",
    help="Ex: PETR4.SA (Brasil), AAPL (EUA), MSFT (EUA)"
).upper()

# Seletores de data
col1, col2 = st.sidebar.columns(2)
with col1:
    start_date = st.date_input(
        "Data Início:",
        value=datetime.now() - timedelta(days=365),
        max_value=datetime.now()
    )

with col2:
    end_date = st.date_input(
        "Data Fim:",
        value=datetime.now(),
        min_value=start_date,
        max_value=datetime.now()
    )

# Botão para atualizar dados
update_button = st.sidebar.button("🔄 Atualizar Dados", type="primary")

# Função para buscar dados
@st.cache_data(ttl=300)  # Cache por 5 minutos
def get_stock_data(symbol, start, end):
    try:
        stock = yf.Ticker(symbol)
        data = stock.history(start=start, end=end)
        info = stock.info
        return data, info
    except Exception as e:
        st.error(f"Erro ao buscar dados para {symbol}: {str(e)}")
        return None, None

# Função para calcular métricas
def calculate_metrics(data):
    if data is None or data.empty:
        return None
    
    latest_price = data['Close'].iloc[-1]
    previous_price = data['Close'].iloc[-2] if len(data) >= 2 else latest_price
    change_pct = ((latest_price - previous_price) / previous_price) * 100
    
    period_high = data['High'].max()
    period_low = data['Low'].min()
    
    return {
        'latest_price': latest_price,
        'change_pct': change_pct,
        'period_high': period_high,
        'period_low': period_low
    }

# Main content
if ticker and (update_button or 'data' not in st.session_state):
    with st.spinner(f"Carregando dados para {ticker}..."):
        data, info = get_stock_data(ticker, start_date, end_date)
        
        if data is not None and not data.empty:
            st.session_state.data = data
            st.session_state.info = info
            st.session_state.ticker = ticker
        else:
            st.error("❌ Não foi possível carregar os dados. Verifique o ticker e tente novamente.")

# Verificar se há dados para exibir
if 'data' in st.session_state and not st.session_state.data.empty:
    data = st.session_state.data
    info = st.session_state.info or {}
    current_ticker = st.session_state.ticker
    
    # Calcular métricas
    metrics = calculate_metrics(data)
    
    if metrics:
        # Exibir nome da empresa se disponível
        company_name = info.get('longName', info.get('shortName', current_ticker))
        st.subheader(f"📊 {company_name} ({current_ticker})")
        
        # MÉTRICAS PRINCIPAIS em colunas
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="💰 Último Preço",
                value=f"R$ {metrics['latest_price']:.2f}" if current_ticker.endswith('.SA') else f"$ {metrics['latest_price']:.2f}",
                delta=f"{metrics['change_pct']:.2f}%"
            )
        
        with col2:
            st.metric(
                label="📈 Variação %",
                value=f"{metrics['change_pct']:.2f}%",
                delta=None
            )
        
        with col3:
            st.metric(
                label="🔝 Máxima do Período",
                value=f"R$ {metrics['period_high']:.2f}" if current_ticker.endswith('.SA') else f"$ {metrics['period_high']:.2f}",
                delta=None
            )
        
        with col4:
            st.metric(
                label="🔻 Mínima do Período",
                value=f"R$ {metrics['period_low']:.2f}" if current_ticker.endswith('.SA') else f"$ {metrics['period_low']:.2f}",
                delta=None
            )
        
        # GRÁFICOS
        st.markdown("---")
        
        # Criar subplots para candlestick e volume
        fig = make_subplots(
            rows=2, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.03,
            subplot_titles=('Gráfico de Candlestick', 'Volume de Negociação'),
            row_width=[0.2, 0.7]
        )
        
        # Gráfico Candlestick
        fig.add_trace(
            go.Candlestick(
                x=data.index,
                open=data['Open'],
                high=data['High'],
                low=data['Low'],
                close=data['Close'],
                name="Preço"
            ), 
            row=1, col=1
        )
        
        # Gráfico de Volume
        colors = ['red' if close < open else 'green' for close, open in zip(data['Close'], data['Open'])]
        fig.add_trace(
            go.Bar(
                x=data.index,
                y=data['Volume'],
                name="Volume",
                marker_color=colors
            ),
            row=2, col=1
        )
        
        # Configurações do layout
        fig.update_layout(
            title=f"Análise Técnica - {current_ticker}",
            yaxis_title="Preço",
            yaxis2_title="Volume",
            xaxis2_title="Data",
            template="plotly_white",
            showlegend=False,
            height=600,
            margin=dict(l=0, r=0, t=40, b=0)
        )
        
        # Remover slider de range
        fig.update_layout(xaxis_rangeslider_visible=False)
        
        # Exibir gráfico
        st.plotly_chart(fig, use_container_width=True)
        
        # TABELA DE DADOS - Dentro de um expander
        with st.expander("📋 Ver Dados Brutos"):
            # Preparar dados para exibição
            display_data = data.copy()
            display_data.index = display_data.index.strftime('%Y-%m-%d')
            
            # Renomear colunas para português
            display_data = display_data.rename(columns={
                'Open': 'Abertura',
                'High': 'Máxima',
                'Low': 'Mínima',
                'Close': 'Fechamento',
                'Volume': 'Volume'
            })
            
            # Formatar números
            for col in ['Abertura', 'Máxima', 'Mínima', 'Fechamento']:
                display_data[col] = display_data[col].round(2)
            
            display_data['Volume'] = display_data['Volume'].apply(lambda x: f"{x:,.0f}")
            
            st.dataframe(
                display_data.sort_index(ascending=False),
                use_container_width=True,
                height=400
            )
        
        # Informações adicionais
        st.markdown("---")
        col1, col2 = st.columns(2)
        
        with col1:
            st.info(f"📅 **Período:** {start_date.strftime('%d/%m/%Y')} até {end_date.strftime('%d/%m/%Y')}")
        
        with col2:
            st.info(f"📊 **Total de dias:** {len(data)} dias de negociação")

else:
    # Tela inicial
    st.info("👆 Insira um ticker válido na barra lateral e clique em 'Atualizar Dados' para começar.")
    
    # Exemplos de tickers
    st.markdown("""
    ### 📝 Exemplos de Tickers:
    
    **🇧🇷 Ações Brasileiras (B3):**
    - PETR4.SA (Petrobras)
    - VALE3.SA (Vale)
    - ITUB4.SA (Itaú)
    - BBDC4.SA (Bradesco)
    
    **🇺🇸 Ações Americanas:**
    - AAPL (Apple)
    - MSFT (Microsoft)
    - GOOGL (Google)
    - TSLA (Tesla)
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.8em;'>
    Dashboard desenvolvido com Streamlit | Dados fornecidos por Yahoo Finance
</div>
""", unsafe_allow_html=True)