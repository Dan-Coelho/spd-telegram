# PRD — Agente de Análise de Ações e Opções via Telegram

## 1. Visão Geral

Automação baseada em agente de IA que, via cron job, coleta e analisa candles diários, volume, notícias e calendário econômico de um conjunto de ações (mínimo 3), e envia ao usuário, via Telegram, sugestões detalhadas de operações com opções, fundamentadas em price action e volume.

---

## 2. Objetivos

- Monitorar automaticamente um conjunto configurável de tickers (ações B3 e/ou NYSE/NASDAQ)
- Identificar padrões de price action e sinais de volume relevantes nos candles diários
- Cruzar sinais técnicos com notícias recentes e eventos do calendário econômico
- Sugerir operações estruturadas com opções (calls, puts, spreads, etc.) com base na análise
- Entregar relatório detalhado e formatado no Telegram, de forma autônoma e agendada

---

## 3. Escopo

### 3.1 In Scope
- Análise de candles diários (OHLCV) de 3 ou mais ações configuráveis
- Identificação de padrões de price action (suporte/resistência, candlestick patterns, tendência, médias móveis, RSI, MACD, Bollinger Bands, ATR)
- Análise de volume (volume relativo, OBV, acumulação/distribuição)
- Coleta de notícias recentes relacionadas a cada ativo
- Coleta e interpretação do calendário econômico (eventos macro relevantes)
- Sugestão de estratégias com opções (compra de call/put, spreads, straddle, strangle, etc.) com justificativa
- Entrega via mensagem Telegram com formatação rica (Markdown)
- Agendamento via cron job configurável
- Configuração dos tickers via arquivo de configuração

### 3.2 Out of Scope
- Execução automática de ordens (a sugestão é apenas informativa)
- Análise de opções exóticas ou derivativos complexos além de opções vanilla e spreads básicos
- Interface web ou dashboard

---

## 4. Stakeholders

| Papel | Responsabilidade |
|---|---|
| Usuário final | Configura tickers, recebe e age sobre as sugestões |
| Agente de IA | Coleta dados, analisa e gera o relatório |
| Telegram Bot | Canal de entrega das notificações |

---

## 5. Arquitetura do Sistema

```
┌─────────────────────────────────────────────────────────┐
│                      Cron Job                           │
│              (APScheduler / crontab)                    │
└─────────────────────────┬───────────────────────────────┘
                          │ dispara
                          ▼
┌─────────────────────────────────────────────────────────┐
│               Orchestrator (main.py)                    │
│         LangChain / LangGraph Agent Pipeline            │
└──┬─────────────────┬──────────────────┬─────────────────┘
   │                 │                  │
   ▼                 ▼                  ▼
┌──────────┐  ┌─────────────┐  ┌──────────────────┐
│ Market   │  │   News      │  │ Economic         │
│ Data     │  │   Agent     │  │ Calendar Agent   │
│ Agent    │  │             │  │                  │
└──┬───────┘  └──────┬──────┘  └────────┬─────────┘
   │                 │                  │
   ▼                 ▼                  ▼
┌──────────┐  ┌─────────────┐  ┌──────────────────┐
│yfinance /│  │NewsAPI /    │  │Investing.com /   │
│brapi.dev │  │GNews /      │  │investing_com     │
│          │  │RSS feeds    │  │python lib        │
└──────────┘  └─────────────┘  └──────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│             Analysis Agent (LLM Core)                   │
│   - Price Action Analysis                               │
│   - Volume Analysis                                     │
│   - Technical Indicators                                │
│   - News Sentiment                                      │
│   - Macro Context                                       │
│   - Options Strategy Suggestion                         │
│  Model: OpenAI GPT-4o / Google Gemini / Groq            │
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│              Telegram Reporter                          │
│        (python-telegram-bot / telebot)                  │
└─────────────────────────────────────────────────────────┘
```

---

## 6. Stack Tecnológica (Ecossistema Python)

| Categoria | Biblioteca / Serviço |
|---|---|
| Linguagem | Python 3.12+ |
| Gerenciador de pacotes | `uv` (pyproject.toml) |
| Agente / Orchestration | `langchain` + `langgraph` |
| LLM Provider | `openai` (GPT-4o) ou `google-generativeai` (Gemini) |
| Dados de mercado | `yfinance`, `brapi.dev` (B3), `pandas-ta` |
| Indicadores técnicos | `pandas-ta`, `ta-lib` (opcional) |
| Notícias | `newsapi-python`, `feedparser` (RSS), `httpx` |
| Calendário econômico | `investpy` ou scraping via `httpx` + `beautifulsoup4` |
| Telegram | `python-telegram-bot` v21+ |
| Agendamento | `APScheduler` ou crontab nativo (via script shell) |
| Configuração | `pydantic-settings`, `.env` |
| Logging | `loguru` |
| Testes | `pytest`, `pytest-asyncio` |

---

## 7. Estrutura de Diretórios

```
spd-telegram/
├── pyproject.toml
├── .env.example
├── prd.md
├── main.py                          # Entry point / cron runner
├── config/
│   └── settings.py                  # Pydantic Settings (env vars, tickers)
├── agents/
│   ├── __init__.py
│   ├── orchestrator.py              # LangGraph pipeline principal
│   ├── market_data_agent.py         # Coleta OHLCV + indicadores
│   ├── news_agent.py                # Coleta e resume notícias
│   ├── calendar_agent.py            # Calendário econômico
│   └── analysis_agent.py            # Análise de price action + sugestão de opções
├── tools/
│   ├── __init__.py
│   ├── yfinance_tool.py             # Wrapper yfinance como LangChain Tool
│   ├── brapi_tool.py                # Wrapper brapi.dev (B3)
│   ├── news_tool.py                 # Wrapper NewsAPI / RSS
│   ├── calendar_tool.py             # Wrapper calendário econômico
│   └── indicators_tool.py           # Cálculo de indicadores técnicos
├── reporters/
│   ├── __init__.py
│   └── telegram_reporter.py         # Formatação e envio via Telegram
├── prompts/
│   ├── analysis_prompt.py           # Prompt de análise técnica e opções
│   └── summary_prompt.py            # Prompt de resumo final para Telegram
└── tests/
    ├── test_market_data.py
    ├── test_analysis.py
    └── test_telegram.py
```

---

## 8. Fluxo de Execução

```
1. Cron dispara main.py (ex: weekdays às 07:00 BRT)
2. Orchestrator inicializa o pipeline LangGraph
3. Para cada ticker configurado (ex: PETR4.SA, VALE3.SA, ITUB4.SA):
   a. market_data_agent coleta os últimos 90 dias de candles diários
   b. indicators_tool calcula: SMA20, SMA50, EMA9, RSI14, MACD, Bollinger Bands, ATR14, OBV, Volume Relativo
   c. news_agent busca as últimas 24-48h de notícias do ativo
4. calendar_agent coleta eventos econômicos dos próximos 5 dias úteis
5. analysis_agent (LLM) processa todos os dados e gera:
   a. Análise de price action (tendência, padrões de candle, suporte/resistência)
   b. Análise de volume (confirmação ou divergência)
   c. Contexto macro (notícias + calendário)
   d. Sugestão de estratégia com opções (call, put, spread, etc.)
   e. Parâmetros sugeridos: strike, vencimento, risco/retorno estimado
   f. Score de confiança (Alta / Média / Baixa)
6. telegram_reporter formata e envia o relatório completo
```

---

## 9. Formato da Mensagem Telegram

```
📊 ANÁLISE DIÁRIA DE OPÇÕES — {DATA}
━━━━━━━━━━━━━━━━━━━━━━━━━━

🔷 PETR4 — R$ 38,45 (+1,2%)

📈 PRICE ACTION
• Tendência: Alta de curto prazo
• Padrão: Engolfo de alta no suporte dos R$ 37,80
• Suporte: R$ 37,80 | Resistência: R$ 40,00
• RSI(14): 58 — neutro/comprador
• MACD: cruzamento positivo (sinal bullish)

📊 VOLUME
• Volume hoje: 42M (152% da média 20d)
• OBV: acumulação confirmada

📰 NOTÍCIAS
• "Petrobras anuncia dividendos acima do esperado" (há 3h)
• "Barril de petróleo sobe 2% no mercado internacional"

💡 SUGESTÃO DE OPÇÕES
• Estratégia: Compra de CALL
• Strike sugerido: R$ 39,00 (ATM+1)
• Vencimento: 3ª sexta-feira do mês seguinte
• Prêmio estimado: R$ 1,20–1,50/contrato
• Risco máximo: prêmio pago
• Objetivo: R$ 40,50–41,00
• Confiança: 🟡 MÉDIA

━━━━━━━━━━━━━━━━━━━━━━━━━━

🔷 VALE3 — [análise similar]

━━━━━━━━━━━━━━━━━━━━━━━━━━

📅 CALENDÁRIO ECONÔMICO (próx. 5 dias)
• Amanhã: IPCA (Brasil) — impacto esperado: médio
• Quinta: CPI EUA — impacto esperado: alto
• Sexta: Payroll EUA — impacto esperado: alto

⚠️ AVISO: Esta análise é informativa e não constitui recomendação de investimento.
```

---

## 10. Configuração (`.env`)

```env
TELEGRAM_BOT_TOKEN=...
TELEGRAM_CHAT_ID=...

OPENAI_API_KEY=...
# ou
GOOGLE_API_KEY=...

NEWS_API_KEY=...

TICKERS=PETR4.SA,VALE3.SA,ITUB4.SA
CRON_SCHEDULE=0 7 * * 1-5
LOOKBACK_DAYS=90
NEWS_LOOKBACK_HOURS=48
CALENDAR_DAYS_AHEAD=5
```

---

## 11. Análise Técnica — Indicadores e Padrões

### 11.1 Indicadores Calculados
| Indicador | Parâmetro | Finalidade |
|---|---|---|
| SMA | 20, 50, 200 períodos | Tendência |
| EMA | 9, 21 períodos | Momentum de curto prazo |
| RSI | 14 períodos | Sobrecompra/sobrevenda |
| MACD | 12, 26, 9 | Momentum e cruzamentos |
| Bollinger Bands | 20, 2σ | Volatilidade e squeeze |
| ATR | 14 períodos | Volatilidade para sizing |
| OBV | — | Confirmação de volume |
| Volume Relativo | média 20d | Intensidade do movimento |

### 11.2 Padrões de Candlestick Detectados
- Engolfo (Bullish/Bearish Engulfing)
- Doji, Hammer, Shooting Star
- Morning Star / Evening Star
- Pin Bar / Inside Bar
- Harami

### 11.3 Estratégias de Opções Sugeridas
| Cenário | Estratégia |
|---|---|
| Alta provável, volatilidade baixa | Compra de Call (ATM ou ligeiramente OTM) |
| Baixa provável, volatilidade baixa | Compra de Put (ATM ou ligeiramente OTM) |
| Alta provável, prêmio alto | Bull Call Spread |
| Baixa provável, prêmio alto | Bear Put Spread |
| Movimento forte esperado (sem direção clara) | Straddle ou Strangle |
| Lateralização esperada | Venda coberta de Call (se titular da ação) |
| Alta volatilidade implícita, movimento esperado | Iron Condor |

---

## 12. Critérios de Qualidade do Sinal

O agente atribuirá um score de confiança baseado em:

| Score | Critério |
|---|---|
| 🟢 ALTA | 3+ indicadores alinhados + confirmação de volume + notícias favoráveis |
| 🟡 MÉDIA | 2 indicadores alinhados ou volume neutro |
| 🔴 BAIXA | Sinais contraditórios ou evento macro de alto impacto pendente |

---

## 13. Agendamento

- **Horário padrão**: Dias úteis às 07:00 BRT (antes da abertura do mercado brasileiro)
- **Implementação primária**: `APScheduler` com timezone `America/Sao_Paulo`
- **Implementação alternativa**: crontab do sistema operacional invocando `python main.py`
- **Proteção**: verificação de dia útil antes de executar (não executa em feriados nacionais)

---

## 14. Tratamento de Erros

- Falha na coleta de dados de mercado: log + skip do ticker + notificação no Telegram
- Falha na API de notícias: análise prossegue sem o contexto de notícias (mencionado no relatório)
- Falha na API do LLM: retry com backoff exponencial (3 tentativas) + fallback para análise puramente técnica sem LLM
- Falha no envio ao Telegram: retry 3x + log local

---

## 15. Segurança e Boas Práticas

- Todas as credenciais via variáveis de ambiente (nunca hardcoded)
- `.env` no `.gitignore`
- Rate limiting respeitado para todas as APIs externas
- Logs estruturados com `loguru` (sem dados sensíveis)
- Disclaimer legal obrigatório em toda mensagem enviada

---

## 16. Métricas de Sucesso

- Taxa de execução bem-sucedida > 95% nos dias úteis
- Tempo total de execução < 3 minutos por ciclo
- Mensagem Telegram entregue em < 5 minutos após o disparo do cron
- Cobertura de testes > 70%

---

## 17. Fases de Desenvolvimento

### Fase 1 — MVP (Semana 1-2)
- [ ] Setup do projeto (pyproject.toml, .env, estrutura de pastas)
- [ ] Coleta de dados de mercado com yfinance
- [ ] Cálculo de indicadores técnicos com pandas-ta
- [ ] Prompt de análise básico com LangChain + OpenAI
- [ ] Envio de mensagem simples ao Telegram

### Fase 2 — Enriquecimento (Semana 3)
- [ ] Integração com NewsAPI / RSS para notícias
- [ ] Integração com calendário econômico
- [ ] Detecção de padrões de candlestick
- [ ] Refinamento do prompt de sugestão de opções

### Fase 3 — Produção (Semana 4)
- [ ] APScheduler + timezone
- [ ] Tratamento de erros e retries
- [ ] Testes automatizados
- [ ] Formatação final da mensagem Telegram
- [ ] Deploy (VPS / Raspberry Pi / Railway / Render)

---

## 18. Dependências Externas e Alternativas

| Serviço | Plano Gratuito | Alternativa |
|---|---|---|
| yfinance | Sim (sem chave) | brapi.dev (B3), Alpha Vantage |
| NewsAPI | 100 req/dia grátis | GNews, RSS feeds (Infomoney, Valor) |
| OpenAI GPT-4o | Pago (pay-per-use) | Groq (Llama 3, grátis com limites), Google Gemini |
| Calendário econômico | — | Scraping Investing.com, ForexFactory |
| Telegram Bot API | Gratuito | — |

---

*Documento gerado em: 2026-05-15*
*Versão: 1.0*
