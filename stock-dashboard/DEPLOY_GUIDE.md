# 🚀 Guia de Deploy no Streamlit Community Cloud

## Pré-requisitos
- [ ] Conta no GitHub
- [ ] Conta no Streamlit Community Cloud (gratuita)
- [ ] Código do dashboard funcionando localmente

## Passo 1: Preparar o Repositório GitHub

### 1.1 Criar Repositório no GitHub
1. Acesse [GitHub.com](https://github.com)
2. Clique em "New repository"
3. Nome sugerido: `stock-dashboard-streamlit`
4. Marque como **Público** (obrigatório para Streamlit Community Cloud gratuito)
5. Clique em "Create repository"

### 1.2 Estrutura de Arquivos
Certifique-se que seu repositório tenha esta estrutura:
```
stock-dashboard-streamlit/
├── app.py
├── requirements.txt
└── README.md
```

### 1.3 Upload dos Arquivos
1. No GitHub, clique em "uploading an existing file"
2. Faça upload dos arquivos `app.py` e `requirements.txt`
3. Ou use Git command line:
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/SEU_USUARIO/stock-dashboard-streamlit.git
git push -u origin main
```

## Passo 2: Deploy no Streamlit Community Cloud

### 2.1 Acessar Streamlit Cloud
1. Acesse [share.streamlit.io](https://share.streamlit.io)
2. Faça login com sua conta GitHub
3. Clique em "New app"

### 2.2 Configurar Deploy
1. **Repository**: Selecione `stock-dashboard-streamlit`
2. **Branch**: `main`
3. **Main file path**: `app.py`
4. **App URL** (opcional): Escolha um nome personalizado como `stock-dashboard-powerbi`

### 2.3 Deploy Avançado
Clique em "Advanced settings" se necessário:
- **Python version**: 3.9
- **Requirements file**: requirements.txt (já detectado automaticamente)

### 2.4 Finalizar Deploy
1. Clique em "Deploy!"
2. Aguarde o processo (2-5 minutos)
3. Seu app estará disponível em: `https://SEU_APP_NAME.streamlit.app`

## Passo 3: Verificar Deploy

### 3.1 Testar o App
1. Acesse o URL fornecido
2. Teste todas as funcionalidades:
   - [ ] Input de ticker funciona
   - [ ] Seletores de data funcionam
   - [ ] Botão de atualizar funciona
   - [ ] Gráficos carregam corretamente
   - [ ] Métricas são exibidas
   - [ ] Tabela de dados aparece no expander

### 3.2 URL para Power BI
Para usar no Power BI, o URL final será:
```
https://SEU_APP_NAME.streamlit.app?embed=true
```

**IMPORTANTE**: O parâmetro `?embed=true` é ESSENCIAL para:
- Remover o header do Streamlit
- Remover o menu lateral
- Criar aparência limpa para embed
- Funcionar corretamente no iframe do Power BI

## Passo 4: Troubleshooting

### 4.1 Problemas Comuns

**App não carrega:**
- Verifique se o repositório é público
- Confirme se o arquivo `requirements.txt` está correto
- Veja os logs no painel do Streamlit Cloud

**Erro de dependências:**
- Verifique se todas as bibliotecas estão no `requirements.txt`
- Use versões específicas das bibliotecas
- Exemplo correto do requirements.txt:
```
streamlit==1.28.0
yfinance==0.2.22
plotly==5.17.0
pandas==2.1.1
numpy==1.24.3
```

**Dados não carregam:**
- Teste com tickers conhecidos: AAPL, PETR4.SA
- Verifique conexão com Yahoo Finance
- yfinance pode ter limitações de rate limiting

### 4.2 Logs e Debug
- Acesse "Manage app" no Streamlit Cloud
- Veja "Logs" para erros detalhados
- Use `st.write()` para debug no código

## Passo 5: Atualizações

### 5.1 Atualizar o App
1. Faça mudanças no código local
2. Commit e push para GitHub:
```bash
git add .
git commit -m "Atualização do dashboard"
git push
```
3. O Streamlit Cloud detecta automaticamente e redeploya

### 5.2 Reboot Manual
Se necessário, no painel do Streamlit Cloud:
- Clique em "Reboot app"
- Aguarde o restart

## ✅ Checklist Final

Antes de usar no Power BI, confirme:
- [ ] App funciona corretamente no Streamlit Cloud
- [ ] URL com `?embed=true` exibe versão limpa
- [ ] Todas as funcionalidades testadas
- [ ] Layout responsivo funciona
- [ ] Dados carregam em tempo razoável (< 10 segundos)

## 🔗 URLs Importantes

- **Streamlit Community Cloud**: https://share.streamlit.io
- **Documentação Streamlit**: https://docs.streamlit.io
- **Status Page**: https://streamlitstatus.com

## ⚡ Dicas de Performance

1. **Cache**: Use `@st.cache_data` para cache de dados
2. **Timeout**: Configure timeout apropriado para yfinance
3. **Limite de requests**: Yahoo Finance tem limites, evite muitas requisições
4. **Dados locais**: Para dados históricos, considere cache por mais tempo