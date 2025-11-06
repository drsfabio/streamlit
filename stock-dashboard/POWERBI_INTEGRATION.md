# 🔌 Guia de Integração com Power BI

## Visão Geral
Este guia mostra como incorporar o dashboard Streamlit dentro de um relatório do Power BI usando HTML Content e iframes.

## Pré-requisitos
- [ ] Dashboard Streamlit funcionando no Streamlit Cloud
- [ ] Power BI Desktop instalado
- [ ] URL do app Streamlit com `?embed=true`

## Método 1: HTML Content (Recomendado)

### Passo 1: Adicionar Visual HTML Content

1. **Abrir Power BI Desktop**
2. **Importar Visual HTML Content:**
   - Clique em "Get more visuals" (ícone de três pontos) no painel de visualizações
   - Procure por "HTML Content"
   - Clique em "Add" para instalar

### Passo 2: Criar Medida DAX para o Iframe

1. **Criar Nova Medida:**
   - No painel "Fields", clique com botão direito em qualquer tabela
   - Selecione "New measure"

2. **Código DAX da Medida:**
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

**⚠️ IMPORTANTE:** Substitua `SEU_APP_NAME` pelo nome real do seu app no Streamlit Cloud.

### Passo 3: Configurar o Visual

1. **Adicionar HTML Content ao Relatório:**
   - Arraste o visual "HTML Content" para o canvas
   - Redimensione para ocupar a área desejada

2. **Configurar Campos:**
   - No painel "Visualizations", em "Fields"
   - Arraste a medida `Streamlit_Dashboard` para o campo "HTML Content"

### Passo 4: Ajustar Configurações

1. **Formatação do Visual:**
   - Selecione o visual HTML Content
   - No painel "Format", configure:
     - **General > Size**: Ajuste largura e altura conforme necessário
     - **General > Position**: Posicione onde desejar

2. **Configurações Avançadas:**
   - **Title**: Desative se não quiser título
   - **Background**: Configure cor de fundo se necessário
   - **Border**: Remova bordas para aparência mais limpa

## Método 2: Web URL (Alternativo)

### Passo 1: Usar Visual Web URL
1. No painel de visualizações, selecione "Web URL"
2. Configure a URL: `https://SEU_APP_NAME.streamlit.app?embed=true`

### Limitações do Método 2:
- Menos controle sobre aparência
- Pode ter problemas de responsividade
- Recomendamos o Método 1

## Configurações Avançadas

### 1. Medida DAX Dinâmica (Opcional)

Para criar um iframe mais flexível com parâmetros dinâmicos:

```dax
Streamlit_Dashboard_Dynamic = 
VAR BaseURL = "https://SEU_APP_NAME.streamlit.app"
VAR EmbedParam = "?embed=true"
VAR FullURL = BaseURL & EmbedParam
RETURN
"<iframe 
    src='" & FullURL & "' 
    width='100%' 
    height='800' 
    frameborder='0' 
    scrolling='auto'
    allowfullscreen='true'
    style='border: none; overflow: hidden; background-color: #ffffff;'>
    <p>Seu navegador não suporta iframes. 
    <a href='" & FullURL & "' target='_blank'>Clique aqui para abrir o dashboard</a></p>
</iframe>"
```

### 2. Responsividade Melhorada

Para melhor responsividade, use esta versão:

```dax
Streamlit_Dashboard_Responsive = 
"<div style='position: relative; width: 100%; height: 800px; overflow: hidden;'>
    <iframe 
        src='https://SEU_APP_NAME.streamlit.app?embed=true' 
        style='position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: none;'
        frameborder='0' 
        scrolling='auto'
        allowfullscreen>
    </iframe>
</div>"
```

### 3. Loading Indicator

Para mostrar indicador de carregamento:

```dax
Streamlit_Dashboard_Loading = 
"<div id='iframe-container' style='position: relative; width: 100%; height: 800px;'>
    <div id='loading' style='position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); 
                            font-family: Arial, sans-serif; color: #666; z-index: 10;'>
        Carregando dashboard...
    </div>
    <iframe 
        src='https://app-avallac.streamlit.app?embed=true' 
        style='width: 100%; height: 100%; border: none;'
        onload='document.getElementById(""loading"").style.display = ""none""'
        frameborder='0' 
        scrolling='auto'>
    </iframe>
</div>"
```

## Configurações de Layout no Power BI

### 1. Página Full Screen
- Configure a página do Power BI para "16:9" ou "Custom"
- Use o iframe como único visual na página para máximo impacto

### 2. Múltiplos Dashboards
Se quiser vários dashboards Streamlit:
- Crie abas no Power BI
- Cada aba com um iframe diferente
- Ou use botões para alternar entre URLs

### 3. Integração com Filtros do Power BI
**Limitação**: O iframe do Streamlit não pode interagir diretamente com filtros do Power BI.
**Solução**: Use parâmetros de URL para passar filtros (requer modificação no código Streamlit).

## Troubleshooting

### Problema: Iframe não carrega
**Soluções:**
1. Verifique se a URL está correta
2. Confirme que `?embed=true` está presente
3. Teste a URL diretamente no navegador
4. Verifique se o app Streamlit está online

### Problema: Visual aparece em branco
**Soluções:**
1. Verifique se o visual HTML Content está instalado corretamente
2. Confirme que a medida DAX está sem erros
3. Tente recriar a medida
4. Verifique configurações de segurança do Power BI

### Problema: Layout não responsivo
**Soluções:**
1. Use a versão responsiva da medida DAX
2. Configure height fixo apropriado (800px recomendado)
3. Teste em diferentes tamanhos de tela

### Problema: Scroll duplo
**Soluções:**
1. Configure `scrolling='auto'` no iframe
2. Ajuste height do iframe para conteúdo
3. Use `overflow: hidden` no container se necessário

## Configurações de Segurança

### 1. Power BI Service (Online)
- Alguns recursos de iframe podem ser limitados
- Teste sempre no Power BI Service após publicação
- Configure permissões de workspace apropriadas

### 2. Certificados SSL
- Streamlit Cloud usa HTTPS automaticamente
- Sem problemas de mixed content

### 3. CORS (Cross-Origin Resource Sharing)
- Streamlit Cloud permite embedding por padrão
- Sem configuração adicional necessária

## Publicação no Power BI Service

### Passo 1: Publicar Relatório
1. No Power BI Desktop, clique em "Publish"
2. Selecione workspace de destino
3. Aguarde upload

### Passo 2: Verificar Online
1. Acesse app.powerbi.com
2. Abra o relatório publicado
3. Verifique se iframe funciona corretamente

### Passo 3: Compartilhar
1. Configure permissões apropriadas
2. Gere link de compartilhamento se necessário
3. Teste com usuários finais

## ✅ Checklist de Implementação

- [ ] App Streamlit funcionando com `?embed=true`
- [ ] Visual HTML Content instalado no Power BI
- [ ] Medida DAX criada corretamente
- [ ] URL substituída na medida
- [ ] Visual configurado no relatório
- [ ] Testado no Power BI Desktop
- [ ] Publicado no Power BI Service
- [ ] Testado online
- [ ] Permissões configuradas

## 🎨 Dicas de Design

1. **Cores**: Configure cores do Streamlit que combinem com tema do Power BI
2. **Tamanhos**: Use height entre 600-1000px dependendo do conteúdo
3. **Posicionamento**: Centralize o iframe na página
4. **Títulos**: Use títulos do Power BI para contextualizar
5. **Loading**: Considere indicadores de carregamento

## 📱 Considerações Mobile

- O iframe funciona em dispositivos móveis
- Streamlit é responsivo por padrão
- Teste em diferentes tamanhos de tela
- Configure height apropriado para mobile

## 🔄 Atualizações

Quando atualizar o dashboard Streamlit:
1. Mudanças são refletidas automaticamente no Power BI
2. Não precisa republicar o relatório Power BI
3. Cache do navegador pode demorar para atualizar (use Ctrl+F5)

## 📊 Monitoramento

- Monitore performance do app Streamlit
- Verifique logs no Streamlit Cloud
- Observe tempo de carregamento no Power BI
- Configure alertas se necessário

## 🔗 URLs de Exemplo

```
Dashboard Principal: https://meu-dashboard.streamlit.app?embed=true
Versão de Teste: https://meu-dashboard-teste.streamlit.app?embed=true
```

## 📋 Template de Medida DAX Final

```dax
Streamlit_Stock_Dashboard = 
"<div style='position: relative; width: 100%; height: 800px; background-color: #f8f9fa;'>
    <iframe 
        src='https://SEU_APP_NAME.streamlit.app?embed=true' 
        style='width: 100%; height: 100%; border: none; border-radius: 8px;'
        frameborder='0' 
        scrolling='auto'
        allowfullscreen
        title='Dashboard de Análise de Ações'>
        <p style='text-align: center; padding: 20px; font-family: Arial, sans-serif;'>
            Carregando dashboard... Se não carregar, 
            <a href='https://SEU_APP_NAME.streamlit.app' target='_blank'>clique aqui</a>
        </p>
    </iframe>
</div>"
```

**Lembre-se**: Substitua `SEU_APP_NAME` pelo nome real do seu app!