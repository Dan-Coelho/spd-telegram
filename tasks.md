# TASKS — Agente de Análise de Ações e Opções via Telegram

> **Como usar:** marque cada subtarefa com `[X]` ao concluí-la. Marque a tarefa pai com `[X]` somente quando todas as subtarefas estiverem concluídas.
> **Referência:** `prd.md` v1.0 — 2026-05-15

---

## LEGENDA DE STATUS

| Marcação | Significado |
|---|---|
| `[ ]` | Pendente |
| `[X]` | Concluído |
| `[~]` | Em progresso |
| `[-]` | Cancelado / descartado |

---

## SPRINT 1 — Setup & Infraestrutura do Projeto
> **Objetivo:** Criar a base do projeto com estrutura de diretórios, dependências, configuração de ambiente e scaffolding de todos os módulos.
> **Duração estimada:** 2–3 dias

---

### TAREFA 1 — Inicialização do Projeto com `uv`

> **Escopo:** Configurar o gerenciador de pacotes `uv`, criar o `pyproject.toml` com todas as dependências previstas no PRD e garantir que o ambiente virtual esteja funcional.

- [x] **1.1** Verificar se `uv` está instalado (`uv --version`); instalar via `pip install uv` ou script oficial caso não esteja
- [x] **1.2** Executar `uv init` na raiz do projeto para gerar a estrutura base (`pyproject.toml`, `.python-version`)
- [x] **1.3** Definir `requires-python = ">=3.13"` no `pyproject.toml`
- [x] **1.4** Adicionar dependências de produção ao `pyproject.toml`:
  - [x] **1.4.1** `langchain` e `langchain-openai` (ou `langchain-google-genai`)
  - [x] **1.4.2** `langgraph`
  - [x] **1.4.3** `openai`
  - [x] **1.4.4** `yfinance`
  - [x] **1.4.5** `pandas` e `pandas-ta`
  - [x] **1.4.6** `httpx`
  - [x] **1.4.7** `feedparser`
  - [x] **1.4.8** `newsapi-python`
  - [x] **1.4.9** `beautifulsoup4` e `lxml`
  - [x] **1.4.10** `python-telegram-bot` (v21+)
  - [x] **1.4.11** `APScheduler`
  - [x] **1.4.12** `pydantic-settings`
  - [x] **1.4.13** `loguru`
  - [x] **1.4.14** `python-dotenv`
- [x] **1.5** Adicionar dependências de desenvolvimento ao `pyproject.toml` (`[dependency-groups]` dev):
  - [x] **1.5.1** `pytest`
  - [x] **1.5.2** `pytest-asyncio`
  - [x] **1.5.3** `pytest-mock`
  - [x] **1.5.4** `ruff` (linter + formatter)
- [x] **1.6** Executar `uv sync` e verificar que o ambiente virtual é criado em `.venv/` sem erros
- [x] **1.7** Confirmar que `python --version` dentro do venv retorna 3.13+

---

### TAREFA 2 — Estrutura de Diretórios e Scaffolding

> **Escopo:** Criar todos os diretórios e arquivos `__init__.py` e arquivos-esqueleto conforme a estrutura definida no PRD seção 7, com docstrings básicas de orientação em cada arquivo.

- [x] **2.1** Criar diretório `config/` na raiz do projeto
  - [x] **2.1.1** Criar `config/__init__.py` vazio
  - [x] **2.1.2** Criar `config/settings.py` com classe `Settings(BaseSettings)` vazia (apenas imports e estrutura)
- [x] **2.2** Criar diretório `agents/` na raiz do projeto
  - [x] **2.2.1** Criar `agents/__init__.py` vazio
  - [x] **2.2.2** Criar `agents/orchestrator.py` com função `run_pipeline()` como stub (pass + docstring)
  - [x] **2.2.3** Criar `agents/market_data_agent.py` com função `fetch_market_data()` como stub
  - [x] **2.2.4** Criar `agents/news_agent.py` com função `fetch_news()` como stub
  - [x] **2.2.5** Criar `agents/calendar_agent.py` com função `fetch_economic_calendar()` como stub
  - [x] **2.2.6** Criar `agents/analysis_agent.py` com função `run_analysis()` como stub
- [x] **2.3** Criar diretório `tools/` na raiz do projeto
  - [x] **2.3.1** Criar `tools/__init__.py` vazio
  - [x] **2.3.2** Criar `tools/yfinance_tool.py` com classe/função stub
  - [x] **2.3.3** Criar `tools/brapi_tool.py` com classe/função stub
  - [x] **2.3.4** Criar `tools/news_tool.py` com classe/função stub
  - [x] **2.3.5** Criar `tools/calendar_tool.py` com classe/função stub
  - [x] **2.3.6** Criar `tools/indicators_tool.py` com classe/função stub
- [x] **2.4** Criar diretório `reporters/`
  - [x] **2.4.1** Criar `reporters/__init__.py` vazio
  - [x] **2.4.2** Criar `reporters/telegram_reporter.py` com classe `TelegramReporter` stub
- [x] **2.5** Criar diretório `prompts/`
  - [x] **2.5.1** Criar `prompts/__init__.py` vazio
  - [x] **2.5.2** Criar `prompts/analysis_prompt.py` com constante `ANALYSIS_PROMPT_TEMPLATE = ""` (placeholder)
  - [x] **2.5.3** Criar `prompts/summary_prompt.py` com constante `SUMMARY_PROMPT_TEMPLATE = ""` (placeholder)
- [x] **2.6** Criar diretório `tests/`
  - [x] **2.6.1** Criar `tests/__init__.py` vazio
  - [x] **2.6.2** Criar `tests/test_market_data.py` com stub de um teste (`assert True`)
  - [x] **2.6.3** Criar `tests/test_analysis.py` com stub de um teste
  - [x] **2.6.4** Criar `tests/test_telegram.py` com stub de um teste
- [x] **2.7** Criar `main.py` na raiz com bloco `if __name__ == "__main__": pass` e import do orchestrator

---

### TAREFA 3 — Configuração de Ambiente (`.env` e `Settings`)

> **Escopo:** Criar o arquivo `.env.example`, configurar `pydantic-settings` para leitura das variáveis de ambiente e garantir que todos os parâmetros do PRD seção 10 sejam cobertos com validação de tipo e valores padrão.

- [x] **3.1** Criar `.env.example` na raiz com todos os campos previstos no PRD:
  - [x] **3.1.1** `TELEGRAM_BOT_TOKEN` (string obrigatória)
  - [x] **3.1.2** `TELEGRAM_CHAT_ID` (string obrigatória)
  - [x] **3.1.3** `OPENAI_API_KEY` (string opcional, comentada)
  - [x] **3.1.4** `GOOGLE_API_KEY` (string opcional, comentada)
  - [x] **3.1.5** `NEWS_API_KEY` (string obrigatória)
  - [x] **3.1.6** `TICKERS` (string separada por vírgula, ex: `PETR4.SA,VALE3.SA,ITUB4.SA`)
  - [x] **3.1.7** `CRON_SCHEDULE` (string cron, padrão `0 7 * * 1-5`)
  - [x] **3.1.8** `LOOKBACK_DAYS` (inteiro, padrão `90`)
  - [x] **3.1.9** `NEWS_LOOKBACK_HOURS` (inteiro, padrão `48`)
  - [x] **3.1.10** `CALENDAR_DAYS_AHEAD` (inteiro, padrão `5`)
  - [x] **3.1.11** `LLM_PROVIDER` (enum: `openai` | `gemini` | `groq`, padrão `openai`)
  - [x] **3.1.12** `LOG_LEVEL` (string, padrão `INFO`)
- [x] **3.2** Implementar `config/settings.py` com `pydantic-settings`:
  - [x] **3.2.1** Importar `BaseSettings` de `pydantic_settings` e `Field` de `pydantic`
  - [x] **3.2.2** Criar campo `telegram_bot_token: str` com `Field(...)`
  - [x] **3.2.3** Criar campo `telegram_chat_id: str` com `Field(...)`
  - [x] **3.2.4** Criar campo `openai_api_key: str | None = None`
  - [x] **3.2.5** Criar campo `google_api_key: str | None = None`
  - [x] **3.2.6** Criar campo `news_api_key: str` com `Field(...)`
  - [x] **3.2.7** Criar campo `tickers: list[str]` com validator que faz split por vírgula a partir do valor string do `.env`
  - [x] **3.2.8** Criar campo `cron_schedule: str = "0 7 * * 1-5"`
  - [x] **3.2.9** Criar campo `lookback_days: int = 90`
  - [x] **3.2.10** Criar campo `news_lookback_hours: int = 48`
  - [x] **3.2.11** Criar campo `calendar_days_ahead: int = 5`
  - [x] **3.2.12** Criar campo `llm_provider: str = "openai"`
  - [x] **3.2.13** Criar campo `log_level: str = "INFO"`
  - [x] **3.2.14** Configurar `model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")`
  - [x] **3.2.15** Criar instância singleton `settings = Settings()` no final do arquivo
- [x] **3.3** Criar `.gitignore` com entradas para `.env`, `.venv/`, `__pycache__/`, `*.pyc`, `.pytest_cache/`, `*.egg-info/`
- [x] **3.4** Copiar `.env.example` para `.env` local e preencher com valores de teste

---

### TAREFA 4 — Configuração de Logging com `loguru`

> **Escopo:** Centralizar a configuração do `loguru` para que todos os módulos importem e usem o mesmo logger configurado, com nível dinâmico via settings e formato estruturado.

- [x] **4.1** Criar `config/logging_config.py`
- [x] **4.2** Importar `loguru.logger` e `settings` de `config.settings`
- [x] **4.3** Configurar o sink padrão (stdout) com formato: `"{time:YYYY-MM-DD HH:mm:ss} | {level} | {module}:{line} — {message}"`
- [x] **4.4** Configurar nível de log dinamicamente via `settings.log_level`
- [x] **4.5** Adicionar sink de arquivo rotacionado: `logs/app.log` com rotação diária e retenção de 7 dias
- [x] **4.6** Criar diretório `logs/` e adicionar ao `.gitignore`
- [x] **4.7** Exportar função `setup_logging()` que deve ser chamada no `main.py`
- [x] **4.8** Importar e chamar `setup_logging()` no `main.py`

---

### TAREFA 5 — Configuração do Ruff (Linter e Formatter)

> **Escopo:** Configurar `ruff` via `pyproject.toml` para lint e formatação consistente em todo o projeto.

- [x] **5.1** Adicionar seção `[tool.ruff]` no `pyproject.toml`
- [x] **5.2** Configurar `line-length = 100`
- [x] **5.3** Configurar `target-version = "py312"`
- [x] **5.4** Habilitar regras: `["E", "W", "F", "I", "UP"]` (erros, warnings, pyflakes, isort, pyupgrade)
- [x] **5.5** Executar `uv run ruff check .` e corrigir eventuais issues no scaffolding
- [x] **5.6** Executar `uv run ruff format .` para formatar todos os arquivos criados

---

## SPRINT 2 — Coleta e Processamento de Dados de Mercado
> **Objetivo:** Implementar completamente a coleta de candles OHLCV, cálculo de todos os indicadores técnicos e detecção de padrões de candlestick.
> **Duração estimada:** 3–4 dias

---

### TAREFA 6 — Implementação do `yfinance_tool.py`

> **Escopo:** Criar um wrapper robusto sobre a biblioteca `yfinance` que retorne um `pandas.DataFrame` com os candles OHLCV dos últimos N dias para um ticker. Deve tratar erros, tickers inválidos e dados ausentes.

- [x] **6.1** Importar `yfinance as yf`, `pandas as pd`, `loguru.logger` e `settings`
- [x] **6.2** Criar função `fetch_ohlcv(ticker: str, lookback_days: int) -> pd.DataFrame`:
  - [x] **6.2.1** Calcular `start_date` subtraindo `lookback_days` da data atual com `datetime.timedelta`
  - [x] **6.2.2** Chamar `yf.download(ticker, start=start_date, interval="1d", auto_adjust=True)` com `progress=False`
  - [x] **6.2.3** Validar que o DataFrame retornado não está vazio; levantar `ValueError` com mensagem clara se vazio
  - [x] **6.2.4** Renomear colunas para lowercase: `open`, `high`, `low`, `close`, `volume`
  - [x] **6.2.5** Descartar linhas com `NaN` em qualquer coluna OHLCV
  - [x] **6.2.6** Ordenar o DataFrame por data (ascending)
  - [x] **6.2.7** Adicionar coluna `ticker` ao DataFrame
  - [x] **6.2.8** Logar quantidade de candles retornados com `logger.debug`
- [x] **6.3** Tratar exceção genérica com `try/except Exception` e logar o erro com `logger.error`; retornar `None` em caso de falha
- [x] **6.4** Criar função `get_current_price(ticker: str) -> float | None` que retorna o último preço de fechamento
- [x] **6.5** Criar função `get_price_change_pct(df: pd.DataFrame) -> float` que retorna a variação percentual do último candle em relação ao anterior

---

### TAREFA 7 — Implementação do `brapi_tool.py` (B3 Fallback)

> **Escopo:** Criar um wrapper para a API `brapi.dev` como fonte alternativa de dados para ações da B3, ativado quando `yfinance` falha ou retorna dados incompletos para tickers `.SA`.

- [x] **7.1** Importar `httpx`, `loguru.logger` e `settings`
- [x] **7.2** Definir constante `BRAPI_BASE_URL = "https://brapi.dev/api"`
- [x] **7.3** Criar função assíncrona `fetch_ohlcv_brapi(ticker: str, lookback_days: int) -> pd.DataFrame | None`:
  - [x] **7.3.1** Remover sufixo `.SA` do ticker se presente (brapi usa apenas o código, ex: `PETR4`)
  - [x] **7.3.2** Montar URL: `{BRAPI_BASE_URL}/quote/{ticker}?range=3mo&interval=1d`
  - [x] **7.3.3** Fazer requisição GET com `httpx.AsyncClient` e timeout de 10s
  - [x] **7.3.4** Parsear JSON e extrair lista de candles do campo `results[0].historicalDataPrice`
  - [x] **7.3.5** Converter para `pd.DataFrame` com colunas `date`, `open`, `high`, `low`, `close`, `volume`
  - [x] **7.3.6** Converter coluna `date` (timestamp Unix) para `datetime` e definir como índice
  - [x] **7.3.7** Ordenar por data ascending e descartar NaN
- [x] **7.4** Tratar `httpx.HTTPError`, `KeyError` e `ValueError` individualmente com logs específicos

---

### TAREFA 8 — Implementação do `indicators_tool.py`

> **Escopo:** Calcular todos os indicadores técnicos definidos no PRD seção 11.1 sobre o DataFrame OHLCV, retornando o DataFrame enriquecido com novas colunas para cada indicador.

- [ ] **8.1** Importar `pandas_ta as ta`, `pandas as pd` e `loguru.logger`
- [ ] **8.2** Criar função `calculate_indicators(df: pd.DataFrame) -> pd.DataFrame`:
  - [ ] **8.2.1** Calcular SMA20: `df.ta.sma(length=20, append=True)` → coluna `SMA_20`
  - [ ] **8.2.2** Calcular SMA50: `df.ta.sma(length=50, append=True)` → coluna `SMA_50`
  - [ ] **8.2.3** Calcular SMA200: `df.ta.sma(length=200, append=True)` → coluna `SMA_200`
  - [ ] **8.2.4** Calcular EMA9: `df.ta.ema(length=9, append=True)` → coluna `EMA_9`
  - [ ] **8.2.5** Calcular EMA21: `df.ta.ema(length=21, append=True)` → coluna `EMA_21`
  - [ ] **8.2.6** Calcular RSI14: `df.ta.rsi(length=14, append=True)` → coluna `RSI_14`
  - [ ] **8.2.7** Calcular MACD(12,26,9): `df.ta.macd(fast=12, slow=26, signal=9, append=True)` → colunas `MACD_12_26_9`, `MACDh_12_26_9`, `MACDs_12_26_9`
  - [ ] **8.2.8** Calcular Bollinger Bands(20,2): `df.ta.bbands(length=20, std=2, append=True)` → colunas `BBL_20_2.0`, `BBM_20_2.0`, `BBU_20_2.0`, `BBB_20_2.0`
  - [ ] **8.2.9** Calcular ATR14: `df.ta.atr(length=14, append=True)` → coluna `ATRr_14`
  - [ ] **8.2.10** Calcular OBV: `df.ta.obv(append=True)` → coluna `OBV`
  - [ ] **8.2.11** Calcular Volume Relativo: `df['volume_rel'] = df['volume'] / df['volume'].rolling(20).mean()`
- [ ] **8.3** Criar função `get_indicator_summary(df: pd.DataFrame) -> dict` que retorna um dicionário com os valores mais recentes (last row) de cada indicador calculado, para facilitar a passagem ao LLM
- [ ] **8.4** Criar função `detect_macd_crossover(df: pd.DataFrame) -> str` que retorna `"bullish"`, `"bearish"` ou `"none"` com base na última cruzamento de linha MACD vs sinal
- [ ] **8.5** Criar função `classify_rsi(rsi_value: float) -> str` que retorna `"sobrecomprado"` (>70), `"sobrevendido"` (<30) ou `"neutro"`
- [ ] **8.6** Criar função `detect_bollinger_squeeze(df: pd.DataFrame) -> bool` que retorna `True` se a largura das bandas (`BBB`) estiver abaixo do percentil 20 dos últimos 50 candles

---

### TAREFA 9 — Detecção de Padrões de Candlestick

> **Escopo:** Implementar detecção dos padrões de candlestick listados no PRD seção 11.2, retornando uma lista de padrões identificados nos últimos 3 candles.

- [ ] **9.1** Criar arquivo `tools/candlestick_patterns.py`
- [ ] **9.2** Importar `pandas as pd`
- [ ] **9.3** Criar função auxiliar `is_bullish(candle: pd.Series) -> bool` — retorna `True` se `close > open`
- [ ] **9.4** Criar função auxiliar `is_bearish(candle: pd.Series) -> bool`
- [ ] **9.5** Criar função auxiliar `body_size(candle: pd.Series) -> float` — retorna `abs(close - open)`
- [ ] **9.6** Criar função auxiliar `upper_shadow(candle: pd.Series) -> float` — retorna `high - max(open, close)`
- [ ] **9.7** Criar função auxiliar `lower_shadow(candle: pd.Series) -> float` — retorna `min(open, close) - low`
- [ ] **9.8** Implementar `detect_doji(candle: pd.Series) -> bool` — corpo < 10% do range total
- [ ] **9.9** Implementar `detect_hammer(candle: pd.Series) -> bool` — sombra inferior >= 2x o corpo, sombra superior pequena, candle de baixa antes
- [ ] **9.10** Implementar `detect_shooting_star(candle: pd.Series) -> bool` — sombra superior >= 2x o corpo, sombra inferior pequena
- [ ] **9.11** Implementar `detect_bullish_engulfing(prev: pd.Series, curr: pd.Series) -> bool` — `prev` bearish, `curr` bullish e engolfa o corpo anterior
- [ ] **9.12** Implementar `detect_bearish_engulfing(prev: pd.Series, curr: pd.Series) -> bool`
- [ ] **9.13** Implementar `detect_morning_star(c1: pd.Series, c2: pd.Series, c3: pd.Series) -> bool` — bearish grande, doji/pequeno, bullish grande que fecha acima do meio do c1
- [ ] **9.14** Implementar `detect_evening_star(c1, c2, c3) -> bool` — inverso do morning star
- [ ] **9.15** Implementar `detect_inside_bar(prev: pd.Series, curr: pd.Series) -> bool` — high e low do curr dentro do range do prev
- [ ] **9.16** Criar função principal `detect_patterns(df: pd.DataFrame) -> list[str]`:
  - [ ] **9.16.1** Pegar os últimos 3 candles do DataFrame
  - [ ] **9.16.2** Executar cada detector sobre os candles relevantes
  - [ ] **9.16.3** Retornar lista de strings com nomes dos padrões detectados (ex: `["Bullish Engulfing", "Hammer"]`)
  - [ ] **9.16.4** Retornar lista vazia se nenhum padrão for detectado
- [ ] **9.17** Adicionar `detect_patterns` ao `tools/__init__.py` para facilitar importação

---

### TAREFA 10 — Implementação do `market_data_agent.py`

> **Escopo:** Orquestrar a coleta de dados de mercado para um ticker, usando `yfinance_tool` com fallback para `brapi_tool`, calcular indicadores, detectar padrões e retornar uma estrutura de dados consolidada por ticker.

- [ ] **10.1** Definir dataclass ou TypedDict `MarketDataResult` com campos:
  - [ ] **10.1.1** `ticker: str`
  - [ ] **10.1.2** `current_price: float`
  - [ ] **10.1.3** `price_change_pct: float`
  - [ ] **10.1.4** `df: pd.DataFrame` (OHLCV + indicadores)
  - [ ] **10.1.5** `indicators: dict` (resumo dos valores mais recentes)
  - [ ] **10.1.6** `patterns: list[str]`
  - [ ] **10.1.7** `support_level: float`
  - [ ] **10.1.8** `resistance_level: float`
  - [ ] **10.1.9** `data_source: str` (`"yfinance"` ou `"brapi"`)
  - [ ] **10.1.10** `error: str | None`
- [ ] **10.2** Implementar função `calculate_support_resistance(df: pd.DataFrame) -> tuple[float, float]`:
  - [ ] **10.2.1** Calcular suporte como o mínimo dos últimos 20 candles
  - [ ] **10.2.2** Calcular resistência como o máximo dos últimos 20 candles
- [ ] **10.3** Implementar função `fetch_market_data(ticker: str) -> MarketDataResult`:
  - [ ] **10.3.1** Tentar coletar via `yfinance_tool.fetch_ohlcv()`
  - [ ] **10.3.2** Se retornar `None` ou lançar exceção, tentar `brapi_tool.fetch_ohlcv_brapi()` como fallback
  - [ ] **10.3.3** Se ambos falharem, retornar `MarketDataResult` com `error` preenchido
  - [ ] **10.3.4** Chamar `indicators_tool.calculate_indicators()` sobre o DataFrame
  - [ ] **10.3.5** Chamar `indicators_tool.get_indicator_summary()` para obter o dict de resumo
  - [ ] **10.3.6** Chamar `candlestick_patterns.detect_patterns()` para obter lista de padrões
  - [ ] **10.3.7** Chamar `calculate_support_resistance()` para obter suporte e resistência
  - [ ] **10.3.8** Chamar `yfinance_tool.get_current_price()` e `get_price_change_pct()`
  - [ ] **10.3.9** Logar o sucesso ou falha com `logger.info` / `logger.error`
  - [ ] **10.3.10** Retornar `MarketDataResult` preenchido
- [ ] **10.4** Implementar função `fetch_all_tickers(tickers: list[str]) -> list[MarketDataResult]` que itera sobre todos os tickers e coleta dados em paralelo usando `asyncio.gather` ou sequencialmente com tratamento individual de erros

---

## SPRINT 3 — Notícias, Calendário Econômico e LLM
> **Objetivo:** Integrar as fontes de contexto fundamentalista (notícias e calendário econômico), implementar o agente de análise LLM e construir os prompts de análise técnica e sugestão de opções.
> **Duração estimada:** 4–5 dias

---

### TAREFA 11 — Implementação do `news_tool.py`

> **Escopo:** Criar um wrapper que busca notícias recentes de múltiplas fontes (NewsAPI e RSS feeds) para um determinado ticker, retornando uma lista de artigos com título, resumo, fonte e tempo relativo de publicação.

- [ ] **11.1** Definir dataclass `NewsArticle` com campos: `title: str`, `summary: str`, `source: str`, `url: str`, `published_at: datetime`, `age_hours: float`
- [ ] **11.2** Implementar `fetch_from_newsapi(ticker: str, company_name: str, lookback_hours: int) -> list[NewsArticle]`:
  - [ ] **11.2.1** Instanciar `NewsApiClient(api_key=settings.news_api_key)`
  - [ ] **11.2.2** Calcular `from_date` subtraindo `lookback_hours` horas da data/hora atual
  - [ ] **11.2.3** Chamar `get_everything(q=f"{ticker} OR {company_name}", from_param=from_date, language="pt", sort_by="publishedAt", page_size=5)`
  - [ ] **11.2.4** Se a busca em português não retornar resultados, repetir com `language="en"`
  - [ ] **11.2.5** Parsear cada artigo no response em `NewsArticle`, calculando `age_hours` como diferença entre `datetime.utcnow()` e `published_at`
  - [ ] **11.2.6** Retornar lista ordenada por `published_at` descending, limitada a 5 artigos
  - [ ] **11.2.7** Tratar `NewsApiException` logando o erro e retornando lista vazia
- [ ] **11.3** Implementar `fetch_from_rss(ticker: str, rss_urls: list[str]) -> list[NewsArticle]`:
  - [ ] **11.3.1** Definir lista de RSS feeds padrão: Infomoney, Valor Econômico, Reuters Brasil
  - [ ] **11.3.2** Para cada URL, usar `feedparser.parse(url)` para obter o feed
  - [ ] **11.3.3** Filtrar entradas cujo `title` ou `summary` contenha o `ticker` (case insensitive)
  - [ ] **11.3.4** Converter cada entrada válida em `NewsArticle`
  - [ ] **11.3.5** Tratar exceções de parsing ou acesso ao feed individualmente
  - [ ] **11.3.6** Retornar lista unificada, sem duplicatas (deduplicar por URL)
- [ ] **11.4** Criar função principal `fetch_news(ticker: str, company_name: str) -> list[NewsArticle]`:
  - [ ] **11.4.1** Combinar resultados de NewsAPI e RSS
  - [ ] **11.4.2** Deduplicar por URL e ordenar por data decrescente
  - [ ] **11.4.3** Limitar a 8 artigos no total
  - [ ] **11.4.4** Logar quantidade de artigos encontrados por fonte
- [ ] **11.5** Criar dicionário `TICKER_TO_COMPANY` mapeando tickers conhecidos a nomes de empresas (ex: `"PETR4.SA": "Petrobras"`, `"VALE3.SA": "Vale"`, `"ITUB4.SA": "Itaú Unibanco"`)

---

### TAREFA 12 — Implementação do `news_agent.py`

> **Escopo:** Orquestrar a busca de notícias para todos os tickers configurados, adicionando metadados de contexto e tratamento de falhas por ticker.

- [ ] **12.1** Definir TypedDict `NewsResult` com campos: `ticker: str`, `articles: list[NewsArticle]`, `error: str | None`
- [ ] **12.2** Implementar `fetch_news_for_ticker(ticker: str) -> NewsResult`:
  - [ ] **12.2.1** Resolver o nome da empresa via `TICKER_TO_COMPANY` (fallback: usar o próprio ticker sem sufixo `.SA`)
  - [ ] **12.2.2** Chamar `news_tool.fetch_news()` em bloco `try/except`
  - [ ] **12.2.3** Retornar `NewsResult` preenchido, com `error=None` em caso de sucesso
- [ ] **12.3** Implementar `fetch_news_for_all(tickers: list[str]) -> list[NewsResult]`:
  - [ ] **12.3.1** Iterar sobre tickers sequencialmente (respeitar rate limit de 100 req/dia do NewsAPI)
  - [ ] **12.3.2** Adicionar delay de 1 segundo entre chamadas para evitar throttling
  - [ ] **12.3.3** Logar progresso: `"Buscando notícias para {ticker} ({i}/{total})"`

---

### TAREFA 13 — Implementação do `calendar_tool.py`

> **Escopo:** Coletar eventos do calendário econômico (IPCA, CPI, Payroll, SELIC, Fed Funds, PIB, etc.) para os próximos N dias úteis, classificados por impacto (Alto / Médio / Baixo).

- [ ] **13.1** Definir dataclass `EconomicEvent` com campos: `date: date`, `time: str`, `country: str`, `event_name: str`, `impact: str` (`"Alto"`, `"Médio"`, `"Baixo"`), `previous: str`, `forecast: str`, `actual: str`
- [ ] **13.2** Implementar `fetch_from_investing_scraper(days_ahead: int) -> list[EconomicEvent]`:
  - [ ] **13.2.1** Usar `httpx` com headers de User-Agent para acessar `https://br.investing.com/economic-calendar/`
  - [ ] **13.2.2** Parsear HTML com `beautifulsoup4` e `lxml`
  - [ ] **13.2.3** Extrair tabela `#economicCalendarData` com linhas de eventos
  - [ ] **13.2.4** Para cada linha, extrair: data, hora, país, nome do evento, ícone de impacto (bull icons)
  - [ ] **13.2.5** Mapear ícones de impacto para strings `"Alto"` / `"Médio"` / `"Baixo"`
  - [ ] **13.2.6** Filtrar apenas eventos dos próximos `days_ahead` dias
  - [ ] **13.2.7** Filtrar apenas eventos de Brasil e EUA (relevantes para B3)
  - [ ] **13.2.8** Tratar `httpx.HTTPError` e retornar lista vazia com log de erro
- [ ] **13.3** Implementar `fetch_from_forexfactory(days_ahead: int) -> list[EconomicEvent]` como alternativa:
  - [ ] **13.3.1** Acessar `https://www.forexfactory.com/calendar` com `httpx`
  - [ ] **13.3.2** Extrair e parsear eventos de alto e médio impacto para USD e BRL
- [ ] **13.4** Criar função principal `fetch_economic_calendar(days_ahead: int) -> list[EconomicEvent]`:
  - [ ] **13.4.1** Tentar `fetch_from_investing_scraper` primeiro
  - [ ] **13.4.2** Se retornar lista vazia, tentar `fetch_from_forexfactory` como fallback
  - [ ] **13.4.3** Ordenar resultado por `date` ascending
  - [ ] **13.4.4** Logar quantidade de eventos encontrados

---

### TAREFA 14 — Implementação do `calendar_agent.py`

> **Escopo:** Orquestrar a coleta do calendário econômico e formatar os dados para consumo do agente de análise LLM.

- [ ] **14.1** Implementar `fetch_economic_calendar() -> list[EconomicEvent]`:
  - [ ] **14.1.1** Chamar `calendar_tool.fetch_economic_calendar(settings.calendar_days_ahead)`
  - [ ] **14.1.2** Tratar erros e retornar lista vazia com log de aviso
- [ ] **14.2** Implementar `format_calendar_for_prompt(events: list[EconomicEvent]) -> str`:
  - [ ] **14.2.1** Formatar cada evento como: `"{data} | {hora} | {país} | {nome} | Impacto: {impacto} | Anterior: {previous} | Previsão: {forecast}"`
  - [ ] **14.2.2** Retornar string formatada com quebras de linha entre eventos
  - [ ] **14.2.3** Se lista vazia, retornar `"Nenhum evento econômico relevante encontrado para os próximos {N} dias."`
- [ ] **14.3** Implementar `identify_high_impact_events(events: list[EconomicEvent]) -> list[EconomicEvent]` que filtra apenas eventos de impacto `"Alto"` para destacar no relatório

---

### TAREFA 15 — Criação dos Prompts de Análise

> **Escopo:** Elaborar os templates de prompt para o LLM que garantam uma análise técnica completa e uma sugestão de operação com opções bem estruturada, com parâmetros claros e formatação Markdown compatível com o Telegram.

- [ ] **15.1** Implementar `prompts/analysis_prompt.py`:
  - [ ] **15.1.1** Criar `SYSTEM_PROMPT` definindo o papel do LLM como "analista quantitativo especialista em opções e análise técnica do mercado brasileiro"
  - [ ] **15.1.2** Criar `ANALYSIS_PROMPT_TEMPLATE` como string com placeholders `{ticker}`, `{current_price}`, `{price_change_pct}`, `{indicators_summary}`, `{patterns_detected}`, `{support}`, `{resistance}`, `{news_summary}`, `{calendar_events}`
  - [ ] **15.1.3** No template, instruir o LLM a analisar: tendência (curto, médio prazo), sinais dos indicadores, padrões de candle, contexto de volume, notícias e macro
  - [ ] **15.1.4** No template, instruir o LLM a sugerir UMA estratégia de opções com: nome da estratégia, call ou put, strike sugerido, vencimento sugerido, prêmio estimado, risco máximo, objetivo de preço, score de confiança (ALTA/MÉDIA/BAIXA) com justificativa
  - [ ] **15.1.5** Especificar no template que a resposta deve seguir EXATAMENTE o formato Markdown do PRD seção 9 (com emojis e seções)
  - [ ] **15.1.6** Incluir instrução: "Seja conservador ao recomendar opções em dias com eventos de alto impacto pendentes"
- [ ] **15.2** Implementar `prompts/summary_prompt.py`:
  - [ ] **15.2.1** Criar `SUMMARY_PROMPT_TEMPLATE` para consolidar análises individuais de múltiplos tickers em um relatório único
  - [ ] **15.2.2** Incluir placeholder `{individual_analyses}` e `{calendar_section}`
  - [ ] **15.2.3** Incluir instrução para adicionar disclaimer legal ao final
  - [ ] **15.2.4** Especificar limite de mensagem: se o relatório ultrapassar 4000 caracteres, dividir em múltiplas mensagens

---

### TAREFA 16 — Implementação do `analysis_agent.py`

> **Escopo:** Implementar o agente LLM central que recebe os dados coletados de todos os agentes anteriores, constrói o prompt, chama o modelo e retorna o relatório formatado.

- [ ] **16.1** Criar função `build_llm_client()` que instancia o cliente LLM correto com base em `settings.llm_provider`:
  - [ ] **16.1.1** Se `"openai"`: retornar `ChatOpenAI(model="gpt-4o", api_key=settings.openai_api_key, temperature=0.3)`
  - [ ] **16.1.2** Se `"gemini"`: retornar `ChatGoogleGenerativeAI(model="gemini-1.5-pro", api_key=settings.google_api_key, temperature=0.3)`
  - [ ] **16.1.3** Se nenhum for válido: levantar `ValueError("LLM provider inválido ou chave de API não configurada")`
- [ ] **16.2** Criar função `format_indicators_for_prompt(indicators: dict) -> str` que converte o dict de indicadores em string legível para o LLM
- [ ] **16.3** Criar função `format_news_for_prompt(articles: list[NewsArticle]) -> str`:
  - [ ] **16.3.1** Formatar cada artigo como: `"- {title} ({source}, há {age_hours:.0f}h)"`
  - [ ] **16.3.2** Limitar a 5 artigos
  - [ ] **16.3.3** Retornar `"Nenhuma notícia recente encontrada."` se lista vazia
- [ ] **16.4** Implementar `analyze_ticker(market_data: MarketDataResult, news: NewsResult, calendar_str: str) -> str`:
  - [ ] **16.4.1** Preencher `ANALYSIS_PROMPT_TEMPLATE` com todos os dados disponíveis
  - [ ] **16.4.2** Construir lista de mensagens LangChain: `[SystemMessage(SYSTEM_PROMPT), HumanMessage(filled_template)]`
  - [ ] **16.4.3** Chamar `llm.invoke(messages)` com retry via `tenacity`:
    - [ ] **16.4.3.1** Configurar `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=30))`
    - [ ] **16.4.3.2** Logar cada tentativa com número da tentativa
  - [ ] **16.4.4** Extrair `.content` da resposta
  - [ ] **16.4.5** Em caso de falha após 3 tentativas, retornar análise puramente técnica (sem LLM) via função `fallback_technical_analysis()`
  - [ ] **16.4.6** Logar tempo de execução da chamada LLM
- [ ] **16.5** Implementar `fallback_technical_analysis(market_data: MarketDataResult) -> str`:
  - [ ] **16.5.1** Usar apenas os dados calculados (indicadores + padrões) para montar uma análise textual simples sem LLM
  - [ ] **16.5.2** Indicar claramente no texto: `"⚠️ Análise gerada sem IA (fallback técnico)"`
- [ ] **16.6** Implementar `run_analysis(all_market_data: list[MarketDataResult], all_news: list[NewsResult], calendar_events: list[EconomicEvent]) -> str`:
  - [ ] **16.6.1** Formatar o calendário usando `calendar_agent.format_calendar_for_prompt()`
  - [ ] **16.6.2** Para cada ticker, chamar `analyze_ticker()` e coletar as análises individuais
  - [ ] **16.6.3** Montar o relatório final usando `SUMMARY_PROMPT_TEMPLATE` ou concatenação direta
  - [ ] **16.6.4** Adicionar cabeçalho com data/hora atual e rodapé com disclaimer
  - [ ] **16.6.5** Retornar o relatório como string formatada em Markdown

---

### TAREFA 17 — Implementação do Orchestrator (`orchestrator.py`)

> **Escopo:** Implementar o pipeline LangGraph que coordena todos os agentes em sequência, gerencia o estado compartilhado e garante execução ordenada com tratamento de falhas por etapa.

- [ ] **17.1** Definir `TypedDict` `PipelineState` com campos:
  - [ ] **17.1.1** `tickers: list[str]`
  - [ ] **17.1.2** `market_data: list[MarketDataResult]`
  - [ ] **17.1.3** `news: list[NewsResult]`
  - [ ] **17.1.4** `calendar: list[EconomicEvent]`
  - [ ] **17.1.5** `final_report: str`
  - [ ] **17.1.6** `errors: list[str]`
- [ ] **17.2** Implementar cada nó do grafo como função que recebe e retorna `PipelineState`:
  - [ ] **17.2.1** `node_fetch_market_data(state)` — chama `market_data_agent.fetch_all_tickers()`
  - [ ] **17.2.2** `node_fetch_news(state)` — chama `news_agent.fetch_news_for_all()`
  - [ ] **17.2.3** `node_fetch_calendar(state)` — chama `calendar_agent.fetch_economic_calendar()`
  - [ ] **17.2.4** `node_run_analysis(state)` — chama `analysis_agent.run_analysis()`
- [ ] **17.3** Construir o grafo com `StateGraph(PipelineState)`:
  - [ ] **17.3.1** Adicionar nós com `graph.add_node()`
  - [ ] **17.3.2** Definir arestas sequenciais: `START → fetch_market_data → fetch_news → fetch_calendar → run_analysis → END`
  - [ ] **17.3.3** Compilar o grafo com `graph.compile()`
- [ ] **17.4** Implementar função principal `run_pipeline() -> str`:
  - [ ] **17.4.1** Inicializar estado com `tickers=settings.tickers`
  - [ ] **17.4.2** Invocar o grafo compilado
  - [ ] **17.4.3** Retornar `state["final_report"]`
  - [ ] **17.4.4** Logar início e fim do pipeline com timestamps
  - [ ] **17.4.5** Logar duração total de execução

---

## SPRINT 4 — Telegram Reporter, Agendamento e Tratamento de Erros
> **Objetivo:** Implementar o envio formatado ao Telegram, o agendamento via APScheduler, tratamento robusto de erros com retries e integração completa no `main.py`.
> **Duração estimada:** 2–3 dias

---

### TAREFA 18 — Implementação do `telegram_reporter.py`

> **Escopo:** Criar a classe responsável por formatar e enviar o relatório ao Telegram, com suporte a mensagens longas (divisão automática), formatação Markdown e retries em caso de falha.

- [ ] **18.1** Importar `telegram.Bot`, `telegram.constants.ParseMode` de `python-telegram-bot`, `loguru.logger`, `settings` e `tenacity`
- [ ] **18.2** Criar classe `TelegramReporter`:
  - [ ] **18.2.1** Método `__init__(self)` que instancia `self.bot = Bot(token=settings.telegram_bot_token)` e define `self.chat_id = settings.telegram_chat_id`
  - [ ] **18.2.2** Método `split_message(self, text: str, max_length: int = 4000) -> list[str]` que divide o texto em partes respeitando quebras de linha (não corta palavras ou blocos Markdown a meio)
  - [ ] **18.2.3** Método assíncrono `send_part(self, text: str) -> None` com decorator `@retry(stop=stop_after_attempt(3), wait=wait_fixed(5))` que chama `await self.bot.send_message(chat_id=self.chat_id, text=text, parse_mode=ParseMode.MARKDOWN)`
  - [ ] **18.2.4** Método assíncrono `send_report(self, report: str) -> None`:
    - [ ] **18.2.4.1** Chamar `split_message()` para dividir o relatório em partes
    - [ ] **18.2.4.2** Enviar cada parte sequencialmente com delay de 0.5s entre elas
    - [ ] **18.2.4.3** Logar `"Enviando parte {i}/{total} ao Telegram"`
    - [ ] **18.2.4.4** Em caso de falha irrecuperável, logar o erro e tentar enviar mensagem de fallback: `"⚠️ Erro ao enviar relatório completo. Verifique os logs."`
  - [ ] **18.2.5** Método assíncrono `send_error_notification(self, error_msg: str) -> None` que envia notificação de erro ao Telegram com formato: `"🔴 ERRO NO AGENTE\n{error_msg}"`
  - [ ] **18.2.6** Método assíncrono `send_startup_notification(self) -> None` que envia `"✅ Agente iniciado com sucesso. Próxima análise: {próximo_horário}"`
- [ ] **18.3** Tratar `telegram.error.TelegramError` separadamente dos outros erros HTTP
- [ ] **18.4** Adicionar `parse_mode=ParseMode.MARKDOWN_V2` como opção alternativa com função de escape dos caracteres especiais

---

### TAREFA 19 — Implementação do Agendamento com `APScheduler`

> **Escopo:** Configurar o `APScheduler` para disparar o pipeline nos horários configurados, com suporte a timezone, verificação de dia útil e logging de execuções agendadas.

- [ ] **19.1** Criar arquivo `scheduler.py` na raiz (ou dentro de `config/`)
- [ ] **19.2** Importar `AsyncIOScheduler` de `apscheduler.schedulers.asyncio` e `CronTrigger` de `apscheduler.triggers.cron`
- [ ] **19.3** Importar `ZoneInfo` de `zoneinfo` (Python 3.9+) para timezone `America/Sao_Paulo`
- [ ] **19.4** Implementar `create_scheduler() -> AsyncIOScheduler`:
  - [ ] **19.4.1** Instanciar `scheduler = AsyncIOScheduler(timezone="America/Sao_Paulo")`
  - [ ] **19.4.2** Parsear `settings.cron_schedule` (ex: `"0 7 * * 1-5"`) para extrair os campos `minute`, `hour`, `day`, `month`, `day_of_week`
  - [ ] **19.4.3** Adicionar job com `scheduler.add_job(run_job, CronTrigger(minute=..., hour=..., ...))`
  - [ ] **19.4.4** Retornar o scheduler configurado
- [ ] **19.5** Implementar a função `run_job()` que será executada pelo scheduler:
  - [ ] **19.5.1** Verificar se hoje é dia útil usando `holidays` lib para feriados brasileiros
  - [ ] **19.5.2** Se for feriado, logar e pular a execução: `"Feriado nacional detectado. Análise não executada."`
  - [ ] **19.5.3** Logar início da execução agendada com timestamp
  - [ ] **19.5.4** Chamar `orchestrator.run_pipeline()` e capturar o relatório
  - [ ] **19.5.5** Chamar `telegram_reporter.send_report(report)` para enviar o resultado
  - [ ] **19.5.6** Em caso de exceção não tratada, chamar `telegram_reporter.send_error_notification()`
  - [ ] **19.5.7** Logar fim da execução com tempo total decorrido
- [ ] **19.6** Adicionar `holidays` à lista de dependências no `pyproject.toml`

---

### TAREFA 20 — Implementação do `main.py`

> **Escopo:** Criar o entry point da aplicação que inicializa o logging, o scheduler e o loop de eventos assíncrono, com suporte a execução imediata via flag `--now` para testes.

- [ ] **20.1** Importar `asyncio`, `argparse`, `loguru`, `setup_logging`, `create_scheduler`, `run_job`
- [ ] **20.2** Implementar função `parse_args() -> argparse.Namespace`:
  - [ ] **20.2.1** Adicionar argumento `--now` (flag booleana) para executar o pipeline imediatamente sem aguardar o agendamento
  - [ ] **20.2.2** Adicionar argumento `--tickers` (string opcional) para sobrescrever os tickers do `.env` na execução
- [ ] **20.3** Implementar função assíncrona `main()`:
  - [ ] **20.3.1** Chamar `setup_logging()`
  - [ ] **20.3.2** Parsear argumentos
  - [ ] **20.3.3** Se `--tickers` fornecido, sobrescrever `settings.tickers` com a lista parseada
  - [ ] **20.3.4** Se `--now` fornecido: chamar `run_job()` diretamente e encerrar
  - [ ] **20.3.5** Caso contrário: criar scheduler, iniciar com `scheduler.start()`, enviar `send_startup_notification()` e manter o loop com `asyncio.Event().wait()` ou `while True: await asyncio.sleep(60)`
- [ ] **20.4** Bloco `if __name__ == "__main__": asyncio.run(main())`
- [ ] **20.5** Tratar `KeyboardInterrupt` para encerrar o scheduler com `scheduler.shutdown()` de forma limpa

---

### TAREFA 21 — Tratamento de Erros e Resiliência

> **Escopo:** Garantir que todos os pontos de falha identificados no PRD seção 14 estejam cobertos com estratégias de retry, fallback e notificação.

- [ ] **21.1** Adicionar `tenacity` à lista de dependências no `pyproject.toml`
- [ ] **21.2** Revisar `yfinance_tool.py` e confirmar que `ValueError` e exceções de rede são capturadas e logadas
- [ ] **21.3** Revisar `brapi_tool.py` e confirmar tratamento de timeout e erro HTTP
- [ ] **21.4** Revisar `news_tool.py` e garantir que falha da NewsAPI não interrompe o pipeline (retorna lista vazia)
- [ ] **21.5** Revisar `calendar_tool.py` e garantir que falha no scraping não interrompe o pipeline (retorna lista vazia com aviso no relatório)
- [ ] **21.6** Revisar `analysis_agent.py` e confirmar retry com backoff exponencial na chamada ao LLM (3 tentativas) e funcionamento do fallback técnico
- [ ] **21.7** Revisar `telegram_reporter.py` e confirmar retry 3x com espera fixa de 5s
- [ ] **21.8** Implementar função `health_check() -> dict` em `main.py` que verifica conectividade com cada serviço externo (yfinance, Telegram, LLM API) e loga o resultado
- [ ] **21.9** Chamar `health_check()` na inicialização antes de iniciar o scheduler e logar resultado

---

## SPRINT 5 — Testes Automatizados
> **Objetivo:** Implementar testes unitários e de integração para os módulos principais, atingindo cobertura > 70%.
> **Duração estimada:** 2–3 dias

---

### TAREFA 22 — Configuração do Ambiente de Testes

> **Escopo:** Configurar `pytest`, `pytest-asyncio` e `pytest-mock`, criar fixtures reutilizáveis e dados de teste (mock DataFrames, mock respostas de API).

- [ ] **22.1** Adicionar seção `[tool.pytest.ini_options]` no `pyproject.toml`:
  - [ ] **22.1.1** Configurar `asyncio_mode = "auto"`
  - [ ] **22.1.2** Configurar `testpaths = ["tests"]`
  - [ ] **22.1.3** Configurar `log_cli = true` e `log_level = "DEBUG"`
- [ ] **22.2** Criar `tests/conftest.py` com fixtures:
  - [ ] **22.2.1** `@pytest.fixture sample_ohlcv_df()` que retorna um `pd.DataFrame` com 100 candles de dados sintéticos (preços aleatórios com seed fixo)
  - [ ] **22.2.2** `@pytest.fixture sample_market_data_result()` com `MarketDataResult` preenchido com dados sintéticos
  - [ ] **22.2.3** `@pytest.fixture sample_news_articles()` com lista de 3 `NewsArticle` fictícios
  - [ ] **22.2.4** `@pytest.fixture sample_economic_events()` com lista de 2 `EconomicEvent` fictícios
  - [ ] **22.2.5** `@pytest.fixture mock_settings()` que retorna um objeto `Settings` com valores de teste (sem acessar `.env`)

---

### TAREFA 23 — Testes de Coleta de Dados de Mercado

> **Escopo:** Testar `yfinance_tool.py`, `indicators_tool.py` e `candlestick_patterns.py` com dados sintéticos e mocks.

- [ ] **23.1** Em `tests/test_market_data.py`:
  - [ ] **23.1.1** `test_fetch_ohlcv_returns_dataframe` — mockar `yf.download` e verificar que o retorno é um DataFrame com colunas corretas
  - [ ] **23.1.2** `test_fetch_ohlcv_invalid_ticker` — mockar `yf.download` retornando DataFrame vazio e verificar que a função retorna `None`
  - [ ] **23.1.3** `test_calculate_indicators_adds_columns` — usar `sample_ohlcv_df` e verificar que `calculate_indicators()` adiciona as colunas `SMA_20`, `RSI_14`, `MACD_12_26_9`, etc.
  - [ ] **23.1.4** `test_get_indicator_summary_returns_dict` — verificar que `get_indicator_summary()` retorna dict com chaves esperadas e valores float
  - [ ] **23.1.5** `test_classify_rsi_sobrecomprado` — passar RSI = 75 e verificar retorno `"sobrecomprado"`
  - [ ] **23.1.6** `test_classify_rsi_sobrevendido` — passar RSI = 25
  - [ ] **23.1.7** `test_classify_rsi_neutro` — passar RSI = 50
  - [ ] **23.1.8** `test_detect_bullish_engulfing_detected` — criar dois candles que formam engolfo de alta e verificar que padrão é detectado
  - [ ] **23.1.9** `test_detect_patterns_empty_for_neutral_candles` — criar candles sem padrão e verificar lista vazia
  - [ ] **23.1.10** `test_calculate_support_resistance` — verificar que suporte é o mínimo e resistência é o máximo dos últimos 20 candles

---

### TAREFA 24 — Testes do Módulo de Notícias

> **Escopo:** Testar `news_tool.py` e `news_agent.py` com mocks das APIs externas.

- [ ] **24.1** Em `tests/test_analysis.py` (seção de notícias):
  - [ ] **24.1.1** `test_fetch_from_newsapi_returns_articles` — mockar `NewsApiClient.get_everything()` com resposta válida e verificar lista de `NewsArticle`
  - [ ] **24.1.2** `test_fetch_from_newsapi_handles_exception` — mockar para lançar `NewsApiException` e verificar retorno de lista vazia
  - [ ] **24.1.3** `test_fetch_news_deduplicates_by_url` — criar artigos com URL duplicada e verificar que apenas 1 é retornado
  - [ ] **24.1.4** `test_news_age_hours_calculated_correctly` — criar artigo com `published_at` de 3 horas atrás e verificar `age_hours ≈ 3.0`
  - [ ] **24.1.5** `test_format_news_for_prompt_empty_list` — verificar mensagem padrão quando lista está vazia

---

### TAREFA 25 — Testes do Agente de Análise LLM

> **Escopo:** Testar `analysis_agent.py` com mock do cliente LLM para verificar construção do prompt e fallback.

- [ ] **25.1** Em `tests/test_analysis.py`:
  - [ ] **25.1.1** `test_analyze_ticker_calls_llm` — mockar `llm.invoke()` com resposta válida e verificar que a função retorna string não vazia
  - [ ] **25.1.2** `test_analyze_ticker_uses_fallback_on_llm_failure` — mockar `llm.invoke()` para lançar exceção 3 vezes e verificar que fallback é acionado
  - [ ] **25.1.3** `test_fallback_technical_analysis_contains_ticker` — verificar que o texto de fallback menciona o ticker
  - [ ] **25.1.4** `test_format_indicators_for_prompt_not_empty` — verificar que o dict de indicadores é convertido em string não vazia

---

### TAREFA 26 — Testes do Telegram Reporter

> **Escopo:** Testar `telegram_reporter.py` com mock do `Bot` do Telegram para verificar divisão de mensagens, retry e envio.

- [ ] **26.1** Em `tests/test_telegram.py`:
  - [ ] **26.1.1** `test_split_message_single_part` — texto de 100 chars deve retornar lista com 1 elemento
  - [ ] **26.1.2** `test_split_message_multiple_parts` — texto de 10000 chars deve retornar lista com múltiplas partes, cada uma com ≤ 4000 chars
  - [ ] **26.1.3** `test_split_message_respects_newlines` — verificar que a divisão não ocorre no meio de uma linha
  - [ ] **26.1.4** `test_send_report_calls_bot_send_message` — mockar `Bot.send_message` e verificar que é chamado pelo menos uma vez para um relatório curto
  - [ ] **26.1.5** `test_send_report_retries_on_failure` — mockar `Bot.send_message` para falhar 2 vezes e suceder na 3ª; verificar que é chamado 3 vezes

---

### TAREFA 27 — Execução da Suite de Testes e Cobertura

> **Escopo:** Executar todos os testes, gerar relatório de cobertura e garantir cobertura > 70%.

- [ ] **27.1** Adicionar `pytest-cov` ao grupo dev no `pyproject.toml`
- [ ] **27.2** Executar `uv run pytest --cov=. --cov-report=term-missing` e verificar resultado
- [ ] **27.3** Identificar módulos com cobertura abaixo de 70% e adicionar testes adicionais
- [ ] **27.4** Executar `uv run ruff check .` e corrigir todos os problemas de linting
- [ ] **27.5** Confirmar que todos os testes passam com `uv run pytest -v`

---

## SPRINT 6 — Deploy e Validação em Produção
> **Objetivo:** Preparar o projeto para execução contínua em ambiente de produção, com validação end-to-end e documentação de operação.
> **Duração estimada:** 1–2 dias

---

### TAREFA 28 — Validação End-to-End

> **Escopo:** Executar o pipeline completo com dados reais, verificar a qualidade do relatório gerado e confirmar entrega no Telegram.

- [ ] **28.1** Preencher `.env` com credenciais reais (Telegram, OpenAI/Gemini, NewsAPI)
- [ ] **28.2** Executar `uv run python main.py --now` e verificar:
  - [ ] **28.2.1** Logs indicam coleta bem-sucedida de dados para todos os tickers
  - [ ] **28.2.2** Indicadores técnicos calculados sem erros
  - [ ] **28.2.3** Notícias coletadas para pelo menos 1 ticker
  - [ ] **28.2.4** Calendário econômico retornou pelo menos 1 evento
  - [ ] **28.2.5** LLM gerou análise para todos os tickers sem timeout
  - [ ] **28.2.6** Mensagem entregue no Telegram com formatação correta
  - [ ] **28.2.7** Tempo total de execução < 3 minutos
- [ ] **28.3** Testar cenário de falha: remover `NEWS_API_KEY` do `.env` e confirmar que o pipeline continua e indica ausência de notícias no relatório
- [ ] **28.4** Testar com ticker inválido (ex: `XXXXX.SA`) e confirmar que o pipeline pula o ticker e notifica o erro no relatório

---

### TAREFA 29 — Preparação para Deploy

> **Escopo:** Preparar o projeto para execução em ambiente de produção (VPS, Raspberry Pi, Railway ou Render), com Dockerfile opcional e instruções de inicialização.

- [ ] **29.1** Criar `Dockerfile` (opcional, se deploy via container):
  - [ ] **29.1.1** Base: `python:3.12-slim`
  - [ ] **29.1.2** Instalar `uv` via `pip install uv`
  - [ ] **29.1.3** Copiar `pyproject.toml`, `uv.lock` e código-fonte
  - [ ] **29.1.4** Executar `uv sync --no-dev`
  - [ ] **29.1.5** `CMD ["uv", "run", "python", "main.py"]`
- [ ] **29.2** Criar `.dockerignore` com: `.env`, `.venv/`, `tests/`, `logs/`, `*.pyc`, `__pycache__/`
- [ ] **29.3** Criar `requirements.txt` via `uv export --no-dev > requirements.txt` como alternativa para deploys sem `uv`
- [ ] **29.4** Criar script `start.sh` para sistemas sem Docker:
  - [ ] **29.4.1** Verificar existência do `.env`
  - [ ] **29.4.2** Ativar `.venv`
  - [ ] **29.4.3** Executar `python main.py`
- [ ] **29.5** Testar execução via `crontab` como alternativa ao APScheduler:
  - [ ] **29.5.1** Adicionar entrada: `0 7 * * 1-5 /path/to/start.sh >> /path/to/logs/cron.log 2>&1`
  - [ ] **29.5.2** Verificar que o job é disparado corretamente no horário

---

### TAREFA 30 — Revisão Final e Checklist de Qualidade

> **Escopo:** Revisão final do código, documentação inline e verificação de todos os critérios de qualidade do PRD seção 16.

- [ ] **30.1** Revisar todos os arquivos Python e garantir que não há credenciais hardcoded
- [ ] **30.2** Confirmar que `.env` está no `.gitignore` e não foi commitado
- [ ] **30.3** Confirmar que todos os logs usam `loguru` e não `print()` diretamente
- [ ] **30.4** Confirmar que o disclaimer legal está presente em toda mensagem enviada ao Telegram
- [ ] **30.5** Executar `uv run ruff check .` — zero erros
- [ ] **30.6** Executar `uv run pytest -v` — todos os testes passando
- [ ] **30.7** Executar `uv run python main.py --now` em ambiente limpo e confirmar execução sem erros
- [ ] **30.8** Verificar que a mensagem Telegram é entregue em < 5 minutos após o disparo

---

## RESUMO DE SPRINTS

| Sprint | Foco | Tarefas | Estimativa |
|---|---|---|---|
| Sprint 1 | Setup & Infraestrutura | 1–5 | 2–3 dias |
| Sprint 2 | Dados de Mercado & Indicadores | 6–10 | 3–4 dias |
| Sprint 3 | Notícias, Calendário & LLM | 11–17 | 4–5 dias |
| Sprint 4 | Telegram, Agendamento & Erros | 18–21 | 2–3 dias |
| Sprint 5 | Testes Automatizados | 22–27 | 2–3 dias |
| Sprint 6 | Deploy & Validação | 28–30 | 1–2 dias |
| **Total** | | **30 tarefas / ~130 subtarefas** | **~2–3 semanas** |

---

*Documento gerado em: 2026-05-15*
*Versão: 1.0 — baseado em prd.md v1.0*
