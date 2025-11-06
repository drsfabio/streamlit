# 📈 Dashboard de Análise de Ações - Streamlit + Power BI

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

## 🎯 Objetivo

Dashboard interativo para análise de ações financeiras desenvolvido em Python com Streamlit, otimizado para integração com Power BI através de iframe embedding.

## ✨ Funcionalidades

### 📊 Dashboard Interativo
- **Layout Wide**: Otimizado para embedding no Power BI
- **Interface Limpa**: CSS customizado para aparência profissional
- **Responsivo**: Adapta-se a diferentes tamanhos de tela

### 🎛️ Controles (Sidebar)
- **Campo de Ticker**: Input para código da ação (ex: PETR4.SA, AAPL)
- **Seletores de Data**: Período de análise customizável
- **Botão Atualizar**: Carregamento manual dos dados

### 📈 Visualizações
- **Métricas Principais**: 
  - Último preço
  - Variação percentual
  - Máxima do período
  - Mínima do período
- **Gráfico Candlestick**: Visualização OHLC (Open, High, Low, Close)
- **Gráfico de Volume**: Barras coloridas por direção
- **Tabela de Dados**: Dados brutos em expander

### 🔄 Dados em Tempo Real
- **Fonte**: Yahoo Finance via biblioteca `yfinance`
- **Cache**: Sistema de cache para melhor performance
- **Suporte Global**: Ações brasileiras (.SA) e internacionais

## 🛠️ Tecnologias Utilizadas

- **[Streamlit](https://streamlit.io/)**: Framework web para Python
- **[yfinance](https://pypi.org/project/yfinance/)**: API para dados financeiros
- **[Plotly](https://plotly.com/python/)**: Gráficos interativos
- **[Pandas](https://pandas.pydata.org/)**: Manipulação de dados
- **[NumPy](https://numpy.org/)**: Computação científica

## 📁 Estrutura do Projeto

```
stock-dashboard/
├── app.py                    # Aplicação principal
├── requirements.txt          # Dependências Python
├── README.md                # Este arquivo
├── DEPLOY_GUIDE.md          # Guia de deploy no Streamlit Cloud
└── POWERBI_INTEGRATION.md   # Guia de integração com Power BI
```

## 🚀 Instalação e Uso Local

### Pré-requisitos
- Python 3.8+
- pip

### Passo a Passo

1. **Clone o repositório**
```bash
git clone <URL_DO_REPOSITORIO>
cd stock-dashboard
```

2. **Instale as dependências**
```bash
pip install -r requirements.txt
```

3. **Execute o aplicativo**
```bash
streamlit run app.py
```

4. **Acesse no navegador**
```
http://localhost:8501
```

## ☁️ Deploy na Nuvem

### Streamlit Community Cloud (Gratuito)

Siga o guia detalhado em [`DEPLOY_GUIDE.md`](DEPLOY_GUIDE.md) para fazer deploy gratuito no Streamlit Community Cloud.

**Resumo:**
1. Upload para repositório GitHub público
2. Conectar no [share.streamlit.io](https://share.streamlit.io)
3. Deploy automático
4. URL público gerado automaticamente

## 🔌 Integração com Power BI

### Processo Completo

Consulte o guia detalhado em [`POWERBI_INTEGRATION.md`](POWERBI_INTEGRATION.md) para integração completa.

**Resumo:**
1. **Visual HTML Content** no Power BI
2. **Medida DAX** com código iframe
3. **URL com ?embed=true** para aparência limpa
4. **Configuração responsiva**

### Código DAX Essencial

```dax
Streamlit_Dashboard = 
"<iframe 
    src='https://SEU_APP_NAME.streamlit.app?embed=true' 
    width='100%' 
    height='800' 
    frameborder='0' 
    scrolling='auto'
    style='border: none; overflow: hidden;'>
</iframe>"
```

## 📋 Exemplos de Uso

### Tickers Suportados

**🇧🇷 Ações Brasileiras (B3):**
- `PETR4.SA` - Petrobras
- `VALE3.SA` - Vale
- `ITUB4.SA` - Itaú Unibanco
- `BBDC4.SA` - Bradesco

**🇺🇸 Ações Americanas:**
- `AAPL` - Apple
- `MSFT` - Microsoft
- `GOOGL` - Google
- `TSLA` - Tesla

**🌍 Outras Bolsas:**
- `ASML` - ASML (Europa)
- `TSM` - Taiwan Semiconductor

### Períodos Recomendados
- **Análise Intraday**: 1-5 dias
- **Análise Semanal**: 1-3 meses
- **Análise Mensal**: 6-12 meses
- **Análise Anual**: 2-5 anos

## ⚡ Performance e Otimizações

### Cache de Dados
- Cache de 5 minutos para requisições de dados
- Evita sobrecarga da API do Yahoo Finance
- Melhora tempo de resposta

### Otimizações de Layout
- Layout wide para melhor uso do espaço
- CSS customizado para aparência profissional
- Remoção de elementos desnecessários no modo embed

### Limitações Conhecidas
- Yahoo Finance pode ter rate limiting
- Dados podem ter delay de 15-20 minutos
- Alguns tickers podem não estar disponíveis

## 🔧 Configurações Avançadas

### Variáveis de Ambiente (Opcional)
Para configurações avançadas, crie arquivo `.streamlit/config.toml`:

```toml
[server]
headless = true
port = 8501

[theme]
primaryColor = "#FF4B4B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
```

### Cache Personalizado
Ajuste o TTL do cache no código:

```python
@st.cache_data(ttl=300)  # 5 minutos
def get_stock_data(symbol, start, end):
    # ... código ...
```

## 🐛 Troubleshooting

### Problemas Comuns

**1. Dados não carregam**
- Verifique conexão com internet
- Teste com ticker conhecido (AAPL)
- Verifique se Yahoo Finance está online

**2. Gráficos não aparecem**
- Verifique se Plotly está instalado
- Limpe cache do navegador
- Reinicie o aplicativo

**3. Erro de dependências**
- Verifique versões no requirements.txt
- Use ambiente virtual limpo
- Reinstale dependências

**4. Layout quebrado no Power BI**
- Verifique se está usando ?embed=true
- Teste URL diretamente no navegador
- Verifique configurações do iframe

### Logs e Debug

Para debug local, adicione no código:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
st.write("Debug info:", data.info())
```

## 📊 Métricas e Monitoramento

### Streamlit Cloud
- Acesse logs no painel administrativo
- Monitore uso de recursos
- Configure alertas de downtime

### Power BI
- Monitore tempo de carregamento
- Verifique taxa de erro de iframe
- Observe feedback dos usuários

## 🤝 Contribuição

### Como Contribuir
1. Fork o repositório
2. Crie branch para feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para branch (`git push origin feature/AmazingFeature`)
5. Abra Pull Request

### Ideias para Melhorias
- [ ] Indicadores técnicos (RSI, MACD, Bollinger Bands)
- [ ] Comparação entre múltiplas ações
- [ ] Alertas de preço
- [ ] Exportação de dados
- [ ] Modo escuro
- [ ] Mais exchanges internacionais

## 📝 Changelog

### v1.0.0 (Novembro 2024)
- ✅ Dashboard básico funcional
- ✅ Integração com yfinance
- ✅ Gráficos Plotly interativos
- ✅ Sistema de cache
- ✅ Layout otimizado para Power BI
- ✅ Documentação completa

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para detalhes.

## 📞 Suporte

### Problemas Técnicos
- Abra uma issue no GitHub
- Forneça logs de erro
- Descreva passos para reproduzir

### Dúvidas de Uso
- Consulte a documentação
- Verifique exemplos de código
- Teste com dados conhecidos

### Recursos Úteis
- **Streamlit Docs**: https://docs.streamlit.io
- **yfinance Docs**: https://pypi.org/project/yfinance/
- **Plotly Docs**: https://plotly.com/python/
- **Power BI Docs**: https://docs.microsoft.com/power-bi/

## 🏆 Créditos

Desenvolvido com ❤️ usando:
- **Streamlit** para interface web
- **Yahoo Finance** para dados financeiros
- **Plotly** para visualizações
- **Power BI** para integração empresarial

---

**⭐ Se este projeto foi útil, considere dar uma estrela no GitHub!**

**🔗 Demo ao vivo**: [Adicione aqui a URL do seu app quando fizer deploy]