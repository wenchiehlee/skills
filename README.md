# Skills Registry

本儲存庫是共享的技能登錄庫，用來集中管理從多個儲存庫收集而來的可重用技能。目標是讓技能更容易被發現、版本化、重用、組合與更新，避免各專案複製到缺少文件或已過期的技能定義。

## 目標

- 將不同儲存庫中的可重用技能集中收集到同一個位置。
- 為每個技能保留清楚的擁有者、來源與版本資訊。
- 讓下游儲存庫能夠偵測本地技能是否已過期。
- 支援從本儲存庫自動取得最新核准版本並更新技能。
- 依照各目標 LLM 的規則部署技能。
- 讓技能能以清楚的邊界與相依性說明彼此組合，支援跨工作流程重用。
- 讓每個技能都能在自身內容與已宣告依賴範圍內自包含，重用時不需要依賴原始來源儲存庫。

## 目前收錄的技能

下表由 `scripts/generate_skills_index.py` 自動產生（每日透過 GitHub Actions 更新），資料同步於機器可讀的 [`skills-index.yaml`](skills-index.yaml)。「修訂日期」為該技能資料夾在 git 中的最後 commit 日期。「repo 數」統計自各技能 `metadata.json` 的 `deployments` 欄位中 `role` 非 `registry` 的筆數，代表已知有幾個下游 repo 在使用這個技能；顯示 `—` 表示該技能尚未登記 `deployments`，不代表沒有人使用。

<!-- SKILLS-TABLE:START -->
| 技能 | 群組 | 分類 | 平台 | 版本 | repo 數 | 說明 | 修訂日期 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [skill-llm-api-client](common/skill-llm-api-client) | common | server-client | — | 1.0.8 | 8 | 統一的 LLM 客戶端函式庫（llm），封裝 Gemini API 金鑰輪轉、skill-llm-api-server 的 codex-cli/gemini-cli 橋接、以及本地 MLX 推論，內建 codex → gemini → mlx 自動備援鏈與智慧路由（Smart Routing）。 | 2026-11-06 |
| [skill-mlx-api-client-ocr](common/skill-mlx-api-client-ocr) | common | document-extraction | — | 1.8.4 | 6 | 呼叫 Mac-mini MLX API Server 的 OCR 客戶端（Tailscale 網內），將 PDF 或圖片轉錄為 Markdown 格式，適用於健康報告、稅務文件、財報等各類文件的數位化分析。 | 2026-12-03 |
| [skill-container-manager-orchestrator](common/skill-container-manager-orchestrator) | common | server-infrastructure | synology-dsm, macos, linux | 1.0.1 | 5 | 跨平台容器管理與遠端協調技能。以 Synology NAS Container Manager 為首要平台，結合 wenchiehlee.quickconnect.to-Container.Manager 配置與 GitOps 自動化，擴展至 Mac mini、樹莓派等跨平台設備的容器遠端監控、同步、部署與維護；包含 Chromium CDP internal Docker network 存取規則。 | 2026-11-06 |
| [skill-stock-investorevent-fetch](common/skill-stock-investorevent-fetch) | common | finance-data | — | 1.3.2 | 4 | 維護財報／法說會、AI、股利、歷史崩盤、NVIDIA 與股市事件六份 raw_event CSV 的組合技能；依事件來源選擇既有產生器，財報季度使用共享解析器，並對齊投資人素材矩陣。 | 2026-10-25 |
| [skill-stock-ma-rsi-bband-macd-peband](common/skill-stock-ma-rsi-bband-macd-peband) | common | finance-analytics | — | 1.10.0 | 3 | 台股個股/ETF技術指標快照（MA/STD/布林通道、RSI、MACD）與標準 common market PE band；PEBand 用 dated EPS historical PE series，支援 trailing TTM EPS builder、forward EPS、forward consensus EPS、離散PE band分類（classify_pe_band，0~5共6段）。calc_pe_band()/calc_pe_band_series()會在樣本窗口內EPS波動超過3倍（EPS_REGIME_CHANGE_RATIO，判定為獲利基期換代而非正常成長）時整組band回傳空值/NaN，不產生從未真實發生過的估值目標。 | 2026-10-25 |
| [skill-stock-fiscal-quarter-resolve](common/skill-stock-fiscal-quarter-resolve) | common | finance-data | — | 1.1.0 | 3 | Deterministic, dependency-free US fiscal-year/quarter resolution shared by skill-company-investorconference-ingest, skill-stock-investorevent-fetch, and ConceptStocks' update_concept_metadata.py. | 2026-10-25 |
| [skill-stock-topcrash](common/skill-stock-topcrash) | common | finance-analytics | — | 1.0.2 | 3 | 任意指數/股票在指定年份範圍內的「崩盤Top N」清單——1/3/5/7/9/11日跌幅、事件標籤、VIX/CNN恐慌貪婪情境、恢復天數與形態(V/U修復)，輸出CSV。 | 2026-10-25 |
| [skill-stock-universe-onboarding](common/skill-stock-universe-onboarding) | common | finance-data | — | 1.0.1 | 3 | Add stocks or tickers to upstream ConceptStocks and TAIEX monitor/focus source lists without editing generated downstream outputs. | 2026-10-25 |
| [skill-theme-competitor-groups-curate](common/skill-theme-competitor-groups-curate) | common | finance-data | — | 0.3.0 | 3 | 維護 data/themes/*.json 的 competitive_groups 與 extra_entities，讓 output/themes/*.md 主題頁面依真實產品/商業模式競爭關係分組，並與 data/enrichment_all/*.json 的 relationships.competitors 交叉比對一致性。 | 2026-10-25 |
| [skill-stock-dynamic-valuation-box](common/skill-stock-dynamic-valuation-box) | common | finance-analytics | — | 1.23.0 | 2 | Render no-look-ahead Taiwan-stock time-price diagrams (2–5 year windows) with dynamic TTM P/E valuation boxes (μ±1σ/±2σ), an optional forward-EPS/forward-PE overlay sourced from Yahoo Finance and/or FactSet consensus feeds, optional matched buy/sell markers, and monthly-revenue/YoY panels, using unadjusted price + statutory-deadline-gated nominal EPS, with a pooled multi-token FinMind rotation so one run can outlast a single account's daily quota. The μ/σ/±1σ/±2σ PE-band math itself is shared with skill-stock-ma-rsi-bband-macd-peband's calc_pe_band_series() rather than reimplemented here — as of peband v1.10.0, that shared function now gaps the valuation box (NaN) for date ranges where the trailing TTM EPS swung past a 3x regime-change threshold within the lookback window, instead of drawing a band that blends two incompatible earnings bases and never corresponds to any real historical price. | 2026-10-25 |
| [skill-finmind-fetch](common/skill-finmind-fetch) | common | financial-data | — | 1.13.0 | 2 | Fetch FinMind Taiwan stock margin/price data and quarterly financial-ratio data, exporting GoodInfo Analyzer-compatible CSVs. | 2026-10-25 |
| [skill-goodinfo-fetch](common/skill-goodinfo-fetch) | common | finance-data | — | 1.4.2 | 2 | Unified dispatcher across the GoodInfo.tw data pipeline: download raw XLS (Python-Actions.GoodInfo), convert to CSV via stage1 extraction (Python-Actions.GoodInfo.Analyzer), and enrich company-level metadata (Python-Actions.GoodInfo.CompanyInfo). Shared Chromium clients use CHROMIUM_CDP_URL and only loopback or the internal chromium:9224 service. | 2026-10-25 |
| [skill-ux-homeassistant-tv](common/skill-ux-homeassistant-tv) | common | ux-design | — | 1.3.0 | 2 | 10-foot UI design, glanceable frosted HUD overlays, and remote-control accessible popup notifications for HomeAssistant on Android TV. Standardized on 60% translucent Dark Slate (#660f172a), position: 0 (TopRight), and verified PiPup REST API payloads. | 2026-10-25 |
| [skill-tw-land-realty-comps](common/skill-tw-land-realty-comps) | common | finance-analytics | — | 1.1.1 | 2 | 下載並彙整內政部不動產成交案件實際資訊資料供應系統（實價登錄）季資料，篩選指定地號/門牌周邊的土地或房屋成交紀錄，輸出近鄰統計、同棟/同段明細、年度活動與加權估值，供土地或房屋資產分析使用。 | 2026-10-25 |
| [skill-google-analytics-monitor](common/skill-google-analytics-monitor) | common | analytics-web | — | 1.1.0 | 2 | 使用 Google Analytics Data API (原生 REST 或 google-analytics-cli) 產生 GA4 網站監控 Markdown/README 報告，支援全站與特定路徑 (Path Filter) 觀測，包含 YAML daily metadata、即時活躍人數、近 7/28 天短期趨勢、近 3 個月流量趨勢、來源/媒介、Top URL、熱門頁面、事件與異常觀察。 | 2026-10-27 |
| [skill-ux-vix](common/skill-ux-vix) | common | ux-design | — | 1.1.0 | 2 | UX styling, design system tokens, and Plotly wrapper architecture for the VIX repository (wenchiehlee-money.github.io/VIX). Use for Taiwan VIX vs TAIEX dual-axis volatility radar, crash stress tests, and Black Swan branding. | 2026-10-25 |
| [skill-mlx-api-client-whisper](common/skill-mlx-api-client-whisper) | common | media-transcription | — | 1.0.3 | 2 | 以 GitHub issue 觸發 Mac-mini 上的 whisper 轉錄 pipeline（skill-mlx-api-server-whisper），並輪詢結果是否已同步回本 repo。支援法說會音訊、YouTube 財經影片等多種來源。 | 2026-10-25 |
| [skill-scribd-pdf-fetch](common/skill-scribd-pdf-fetch) | common | document-ingestion | — | 1.0.1 | 2 | 從 Scribd 文件網址下載乾淨的 PDF 副本，透過外部工具 themrsami/scribd-downloader（headless Chrome + CDP 逐頁列印）執行，本登錄庫不複製該工具原始碼；自動修補 Chrome 130+ 因 excludeSwitches 選項導致啟動即崩潰的相容性問題。 | 2026-10-25 |
| [skill-amplitude-monitor](common/skill-amplitude-monitor) | common | analytics-product | — | 1.0.0 | 2 | 使用 Amplitude 官方 REST API 產生產品行為分析與監控 Markdown/README 報告，涵蓋活躍用戶趨勢 (DAU/WAU/MAU)、事件分佈 (Top Events)、留存率 (Retention) 與漏斗流失 (Funnels)，支援 100% 獨立本機執行（透過 API/Secret Key Basic Auth，不依賴 OAuth 或 Claude）。 | 2026-11-06 |
| [skill-docker-security-coach](common/skill-docker-security-coach) | common | devops-security | — | 1.0.0 | 2 | Coach Docker and Node.js container security audits, hardening recipes, and vulnerability assessments in Traditional Chinese. Use for evaluating Dockerfile practices, container privilege boundaries, npm dependency supply chains, secrets isolation, and producing structured audit reports. | 2026-11-07 |
| [skill-company-enrichment-json](common/skill-company-enrichment-json) | common | finance-data | — | 0.2.0 | 2 | Extract and review My-TW-Coverage Markdown enrichment as atomic JSON using the biztrends.TW focus list. | 2026-10-25 |
| [skill-theme-competitor-analysis](common/skill-theme-competitor-analysis) | common | finance-analytics | — | 0.1.2 | 2 | 依指定 stock id，使用 supply-chain product peer seed 與 relationship rules 區分 brand competitor、ODM peer、server peer 與 supplier/component，並輸出最近三年季度 Revenue、Revenue YoY、Profit、Profit YoY、GM 競爭者分析表。 | 2026-10-25 |
| [skill-company-investorconference-digest](common/skill-company-investorconference-digest) | common | finance-strategy | — | 2.4.6 | 1 | 法說會/earnings call 與財報結果 digest SOP；支援 FIN/GT/IR/Q&A、Skills 財報結果、公司財報文件、Yahoo consensus、預期差、模型修正路徑與美股對台股 read-through。 | 2026-10-25 |
| [skill-mlx-api-server-whisper](common/skill-mlx-api-server-whisper) | common | server-transcription | macos | 2.0.2 | 1 | Mac-mini 上以 self-hosted GitHub Actions runner 執行的語音轉錄 pipeline（whisper 轉錄 → LLM postprocess → CER 校驗 → GT 校正迴圈），透過 issue 驅動、支援多種音訊來源（法說會、YouTube 財經影片…）。 | 2026-10-25 |
| [skill-android-adb-gadget](common/skill-android-adb-gadget) | common | hardware-usb | android, windows | 2.0.0 | 1 | PowerShell module for managing dual ADB transports (USB + Ethernet) on an embedded Android device that exposes a USB composite gadget — handles state detection, Ethernet bootstrapping, safe reboot/recovery, gadget mount, and HID function control. | 2026-10-25 |
| [skill-document-video-storyboard-generate](common/skill-document-video-storyboard-generate) | common | media-production | — | 2.0.0 | 1 | Turn Wikipedia articles, PPT decks, specs or notes into a tool-neutral, anti-AI-slop video storyboard, then export to Google Vids / Gemini, Veo / Sora / Runway / Kling shot lists, a programmatic pycairo+edge-tts MP4 render, or slides with speaker notes. 將長文、簡報或規格轉成與工具無關的影片分鏡，並輸出至 Google Vids、AI 影片工具、程式化渲染或簡報旁白。 | 2026-10-28 |
| [skill-youtube-channel-fetch](common/skill-youtube-channel-fetch) | common | media-ingestion | — | 1.7.0 | 1 | 從 YouTube 財經頻道下載影片（裸頻道網址會合併 /videos+/streams 兩個 tab，網址已指定 /videos 或 /streams 則只查那一個 tab；支援「最新 N 支」或「日期區間」兩種模式），優先嘗試官方逐字稿（youtube-transcript-api）：自動字幕直接寫成 FIN.srt，手動字幕只寫成 GT.srt（不寫 FIN.srt——GT-only 本身就是完整狀態，下游步驟找不到 FIN.srt 時會改用 GT.srt），可用 refine 子指令針對有 GT.srt 但無 FIN.srt 的 stem 補觸發 whisper pipeline 的 refine_fin_srt；沒有逐字稿的才下載音訊、發佈為本 repo 的 GitHub Release 附件並寫入 audio_manifest.json，供 skill-mlx-api-client-whisper 觸發轉錄。 | 2026-10-25 |
| [skill-investment-decision-coach](common/skill-investment-decision-coach) | common | finance-strategy | — | 1.5.0 | 1 | Coach investment decisions in Traditional Chinese with traceable evidence, calibrated confidence, falsifiable theses, comparative advantage, and complementary reasoning frameworks. Use for evaluating opportunities and risks, comparing investor methods or competitor-groups, building investment routines, extracting book-derived investment frameworks, and governing the Skills Registry domain-function taxonomy. | 2026-10-25 |
| [skill-mlx-api-server](common/skill-mlx-api-server) | common | server-inference | macos | 1.4.6 | 1 | 在 Mac-mini (Apple Silicon M4) 本機執行的 AI 推理服務，提供 Baidu Unlimited-OCR 與 GLM-OCR 文件轉錄、單張照片 VLM 分析及 MLX LLM 推理，以 Flask/Waitress 常駐服務形式運行。 | 2026-10-26 |
| [skill-company-revenue-segment-weights](common/skill-company-revenue-segment-weights) | common | finance-data | — | 1.4.0 | 1 | 更新與稽核 company revenue segment weights evidence、quarterly candidates、QA report 與 active snapshot；目前支援 biztrends.TW 台股 InvestorConference/MOPS/IR Markdown evidence，並在更新 company_segment_weights.csv 前產出資料解讀 QA。 | 2026-10-25 |
| [skill-llm-api-server](common/skill-llm-api-server) | common | server-api | synology-dsm | 1.3.5 | 1 | 在 Synology NAS Docker 容器中運行的 LLM CLI 橋接伺服器，將 OpenAI codex-cli（ChatGPT Pro）與 Google gemini-cli 封裝為 Flask/Waitress HTTP API（/exec、/gemini/exec、/smart/exec），供 llm 函式庫的 CodexProvider 遠端呼叫；Chromium CDP 僅透過核准的 internal Docker network 開放。 | 2026-11-07 |
| [skill-company-investorconference-ingest](common/skill-company-investorconference-ingest) | common | finance-data | — | 1.3.2 | 1 | 投資人說明會/財報事件材料蒐集 Ingest 模組；法說會抓音檔、IR、逐字稿，財報事件抓 Skills 財報結果、earnings release、financial tables、SEC filing，並避免對純財報事件產生 FIN/GT。 | 2026-10-25 |
| [skill-theme-cycle-index](common/skill-theme-cycle-index) | common | finance-analytics | — | 1.3.2 | 1 | 套用已審核或已結構化的 company revenue segment weights 到 canonical cycle model；支援 Taiwan 與 United_States pipeline，US 對齊 canonical_cycle_specification 並用 latest-mix proxy 補齊缺 segment quarters，生成對應 company_cycle_index_*.png 並更新 README。 | 2026-10-25 |
| [skill-miz-fetch](common/skill-miz-fetch) | common | document-ingestion | — | 1.3.1 | 1 | Fetch or process authorized EPUB/PDF book sources into Miz.Fetch's chapter Markdown, metadata, JPG assets, and requested book summaries or investment frameworks. | 2026-12-03 |
| [skill-mops-fetch](common/skill-mops-fetch) | common | finance-data | — | 1.3.0 | 1 | Fetch Taiwan MOPS data end to end: download quarterly financial-report PDFs, convert same-stem Markdown sidecars with the skill-mac-mini-ocr hybrid PDF/OCR workflow, track official filing deadlines, and orchestrate the repo's batch/early-filer/health-report fetch pipeline. | 2026-10-25 |
| [skill-sharepoint-sync](common/skill-sharepoint-sync) | common | document-sync | — | 1.3.1 | 1 | Access a single SharePoint file through an approved Microsoft Graph delegated app or policy-compliant local Microsoft Edge with loopback-only CDP remote debugging. | 2026-10-25 |
| [skill-youtube-podcast-feed](common/skill-youtube-podcast-feed) | common | media-publishing | — | 1.3.0 | 1 | Build and validate manifest-driven podcast RSS feeds for YouTube audio archives with correct audio enclosures, Podcasting 2.0 WebVTT transcripts, timestamped HTML timelines, real-time player lyrics, per-channel and combined feeds, and GitHub Pages artifacts. | 2026-10-25 |
| [skill-facebook-fetch](common/skill-facebook-fetch) | common | social-ingestion | — | 1.2.4 | 1 | 管理 Facebook.Fetch 專案的每日粉專/珍藏清單貼文抓取 — 本機執行與 GitHub Actions 共用同一支 run_daily_fetch.py，更新過期的 FB_COOKIE、手動觸發並監看 daily_fetch workflow、排查已知的資料夾命名衝突與 sync 觸發失敗問題。Cookie 擷取只允許本機 loopback CDP。 | 2026-10-25 |
| [skill-youtube-channel-srt-keyframe-extract](common/skill-youtube-channel-srt-keyframe-extract) | common | media-analysis | — | 1.2.1 | 1 | 分析 FIN.srt/GT.srt 逐字稿，用 LLM 找出提及圖表／簡報／數字等視覺重點的時間點，下載對應影片並擷取該時間點的畫面存成帶時間碼的 JPEG，索引 md 裡每張截圖都附上該時間區段的實際逐字稿片段（可關鍵字搜尋）與 LLM 話題推測。 | 2026-10-25 |
| [skill-google-alert-fetch](common/skill-google-alert-fetch) | common | finance-data | — | 1.2.0 | 1 | 維運 GoogleAlertManager 的 Google Alerts 抓取管線，並提供內建 scripts/google_alert_fetch.py 以更新股票觀察/專注清單 CSV、檢查 README/focus CSV 一致性、依 focus CSV 重建 README、同步/匯出 RSS、抓取文章、LLM 分析評分、人工標註與 sync-stale issue 自動化。 | 2026-10-25 |
| [skill-institutional-thesis-research](common/skill-institutional-thesis-research) | common | finance-strategy | — | 1.2.0 | 1 | Maintain auditable five-institution investment thesis research and interpret articles/news through selected institutional lenses for TW-institutional-investment-theses. | 2026-10-25 |
| [skill-ux-design-system](common/skill-ux-design-system) | common | ux-design | — | 1.2.0 | 1 | Master UX Design System and unified visual language across sibling repositories (mkdocs-life, GoogleAlertManager, YoutubeAudio.Fetch, mkdocs-investment, HomeAssistant TV, Synology NAS, My-TW-Coverage). Standardized 10-foot TV HUD on 60% translucent dark slate (#660f172a) and Position 0 TopRight. | 2026-10-25 |
| [skill-ux-google-alert-manager](common/skill-ux-google-alert-manager) | common | ux-design | — | 1.2.0 | 1 | UX styling, component patterns, and interaction design for GoogleAlertManager (GitHub Pages web dashboard). Upgraded mascot to Alert Bird (破曉警報鳥 🐦, Lucide bird) with Alert Orange (#ea580c) theme. | 2026-10-25 |
| [skill-ux-mkdocs-life](common/skill-ux-mkdocs-life) | common | ux-design | — | 1.2.0 | 1 | UX styling, design guidelines, and Material for MkDocs customizations for mkdocs-life. Standardized on LXGW WenKai TC + Quicksand editorial typography and warm paper palette. | 2026-10-25 |
| [skill-company-enrichment-render](common/skill-company-enrichment-render) | common | finance-data | — | 1.1.1 | 1 | Render My-TW-Coverage canonical enrichment JSON into organized Markdown without using Pilot_Reports as an active source. | 2026-10-25 |
| [skill-confluence-sync](common/skill-confluence-sync) | common | document-sync | — | 1.1.0 | 1 | Read and overwrite a single Confluence Wiki page, and read Jira issues/comments, via REST API using CONFLUENCE_EMAIL / CONFLUENCE_API_TOKEN / CONFLUENCE_BASE_URL / CONFLUENCE_PAGE_ID, based on SpillwaveSolutions/confluence-skill. | 2026-11-05 |
| [skill-stock-pipeline-health-monitor](common/skill-stock-pipeline-health-monitor) | common | finance-data | — | 1.1.0 | 1 | 複合技能：委派給所有 skill-*-fetch 抓取技能，維護 Data Health Dashboard 新鮮度、資料系統架構 Repo 角色對照表，並稽核跨 repo CSV 同步 YAML 與 GoodInfo/FinMind 智慧選源。 | 2026-10-25 |
| [skill-tw-legal-search-console](common/skill-tw-legal-search-console) | common | legal-research | — | 1.1.0 | 1 | 台灣人物法律查核搜尋主控台——支援兩種輸入模式：(1) 一篇提及人物的新聞連結 (2) 人名（建議附地區/公司/職稱等輔助資訊）。整合 tw-legal-rag（22,534,636 筆裁判書語義檢索，含引用防護）、司法院裁判書系統即時備援查詢與新聞搜尋佐證，依身分比對信心與風險分級規則產出查核報告。當使用者提供新聞連結或人名，要求「查有無官司」「法律查核」「背景調查」時使用。 | 2026-10-25 |
| [skill-ux-mkdocs-investment](common/skill-ux-mkdocs-investment) | common | ux-design | — | 1.1.0 | 1 | Fintech design system, KPI metric widgets, financial table styling, and Material for MkDocs customizations for mkdocs-investment. Use for stock dashboards, research notes, and asset tracking UIs. | 2026-10-25 |
| [skill-ux-synology-nas](common/skill-ux-synology-nas) | common | ux-design | — | 1.1.0 | 1 | UX styling, Cyber Slate & Synology Blue palette, Armored Pangolin mascot, and MkDocs customizations for wenchiehlee.quickconnect.to on Synology NAS. Use for cloud dashboards, Docker container cards, and Tailscale status. | 2026-10-25 |
| [skill-ux-tw-coverage](common/skill-ux-tw-coverage) | common | ux-design | — | 1.1.0 | 1 | Taiwan stock equity research design system, valuation radar, financial metric badges, and report UI for My-TW-Coverage (GitHub Pages). Use for equity deep-dive notes, target price trackers, and valuation radar. | 2026-10-25 |
| [skill-ux-youtube-audio-fetch](common/skill-ux-youtube-audio-fetch) | common | ux-design | — | 1.1.0 | 1 | UX styling, player components, and tactile media controls for YoutubeAudio.Fetch (GitHub Pages web player & extractor). Use for media player interface, track queues, and dark atmospheric aesthetics. | 2026-10-25 |
| [skill-yahoo-finance-fetch](common/skill-yahoo-finance-fetch) | common | finance-data | — | 1.1.0 | 1 | Fetch Yahoo Finance analyst estimates, daily/60-minute price history, and Wayback Machine historical consensus for Taiwan and US stocks into long-format raw CSVs. | 2026-10-25 |
| [skill-company-decision-report](common/skill-company-decision-report) | common | finance-strategy | — | 1.0.2 | 1 | 生成台股/美股 SVG 投資決策報告（Finguider 卡片 + 營收歷史圖） | 2026-10-25 |
| [skill-stock-market-cost-distribution](common/skill-stock-market-cost-distribution) | common | finance-analytics | — | 1.0.2 | 1 | 台股市場籌碼持股成本分佈模擬（台新小時K+日K暖機雙池模型），輸出一致格式 PNG/CSV 與統一可信度、資料新鮮度標籤。 | 2026-10-25 |
| [skill-usb-gadget-debug](common/skill-usb-gadget-debug) | common | hardware-usb | windows | 1.0.2 | 1 | Enumerate Windows USB devices via SetupAPI to verify USB composite gadget (VID:046D) enumeration, interface presence, and device node status. | 2026-10-25 |
| [skill-usb-gadget-monitor](common/skill-usb-gadget-monitor) | common | hardware-usb | windows | 1.0.2 | 1 | Real-time Tkinter GUI monitor for USB composite gadget (Wired RoomDock) on Windows — tracks USB device status, UVC stream resolution/fps, UAC2 call state, display topology (single/clone/extend), UC app presence, and HID vendor report exchange. | 2026-10-25 |
| [skill-usb-wasapi-capture-debug](common/skill-usb-wasapi-capture-debug) | common | hardware-usb | windows | 1.0.2 | 1 | Enumerate Windows WASAPI capture endpoints via COM IMMDeviceEnumerator to verify UAC2 speakerphone visibility, device state, and active audio sessions. | 2026-10-25 |
| [skill-agent-mission-coordinator](common/skill-agent-mission-coordinator) | common | agent-orchestration | — | 1.0.1 | 1 | Human-approved AI agent mission planning, task binding, approval cards, dispatch, monitoring, verification and safe closure across devices and providers. | 2026-12-01 |
| [skill-company-data-index-sync](common/skill-company-data-index-sync) | common | finance-data | — | 1.0.1 | 1 | 更新本地資料目錄索引，生成批次處理所需的投資標的清單 | 2026-10-25 |
| [skill-company-download-logo](common/skill-company-download-logo) | common | company-assets | — | 1.0.1 | 1 | 指定台灣股票代碼或美股概念股 Ticker，自動下載高解析度公司官方 Logo PNG，並限制在固定大小。 | 2026-10-25 |
| [skill-company-earnings-social-verify](common/skill-company-earnings-social-verify) | common | finance-accounting | — | 1.0.1 | 1 | 財報公布後，從 GitHub Issue 取得貼文內容，與內部 CSV 數字逐欄比對，自動回報差異 | 2026-10-25 |
| [skill-company-investorconference-ir-pdf-md](common/skill-company-investorconference-ir-pdf-md) | common | finance-data | — | 1.0.1 | 1 | Fetch InvestorConference official IR PDFs through ingest, then convert them to Markdown using the repo-local Mac-mini OCR hybrid pipeline with auditable TODO/OCR markers. | 2026-10-25 |
| [skill-company-revenue-expense-profit-predict](common/skill-company-revenue-expense-profit-predict) | common | finance-forecasting | — | 1.0.1 | 1 | 季度損益三線（營業收入 / 總支出 / 營業利益）底部加總預測 SOP | 2026-10-25 |
| [skill-company-revenue-forecast-benchmark](common/skill-company-revenue-forecast-benchmark) | common | finance-forecasting | — | 1.0.1 | 1 | 多模型與分析師共識效能評估標準作業程序。 | 2026-10-25 |
| [skill-company-revenue-predict](common/skill-company-revenue-predict) | common | finance-forecasting | — | 1.0.1 | 1 | 營收預測與 10-Model 評估 SOP | 2026-10-25 |
| [skill-company-segment-viz](common/skill-company-segment-viz) | common | finance-analytics | — | 1.0.1 | 1 | 不需 LLM，用 matplotlib 直接生成美股分部營收靜態 PNG 圖 | 2026-10-25 |
| [skill-stock-earnings-calendar-monitor](common/skill-stock-earnings-calendar-monitor) | common | finance-data | — | 1.0.1 | 1 | 財報行事曆監控：偵測資料缺漏並自動開 Issue，更新 README 看板 | 2026-10-25 |
| [skill-tw-land-geo-signal](common/skill-tw-land-geo-signal) | common | geo-data | — | 1.0.1 | 1 | 查詢桃園市 TY_UPGIS 圖層（甲乙工/容移/都市設計審議等案件位置）與內政部 easymap 地號官方地圖，彙整地號周邊指定半徑的城市信號 CSV 與疊圖 PNG，供土地資產分析使用。 | 2026-10-25 |
| [skill-usb-uvc-4k-capture](common/skill-usb-uvc-4k-capture) | common | hardware-usb | android | 1.0.1 | 1 | Enable camera-agnostic 4K UVC capture on Android BaseUnit: setup_uvc.sh advertises 4K frame descriptor, uvc_camera_forward detects camera max MJPEG resolution at runtime and clamps negotiation — Jieli U20 stays at 1080p, Logitech MeetUp unlocks 3840×2160@30fps. | 2026-10-25 |
| [skill-googlesearch-factsets-fetch](common/skill-googlesearch-factsets-fetch) | common | finance-data | — | 1.0.0 | 1 | 維運 GoogleSearch.Factset 兩階段管線：Stage 0 觀察名單更新（Get觀察名單.py）、Stage 1 Search Group（API key 輪替 + 4 層內容驗證產生 data/md/*.md）、Stage 2 Process Group（品質評分 + 報表 + Google Sheets 上傳），涵蓋 Actions-update-lists.yaml / Actions-search.yaml / Actions-quarantine-files.yaml / Actions-process.yaml 四個 workflow 的手動觸發與除錯，並負責處理與解決 GitHub Issues（每日自動產生的 Quarantine Alert 資料品質議題）。 | 2026-10-25 |
| [skill-router-dsl6740c-config](common/skill-router-dsl6740c-config) | common | server-infrastructure | embedded-linux, web | 1.0.1 | 1 | 中華電信 D-Link DSL-6740C 數據機/路由器 (192.168.1.2) 配置與維護技能。涵蓋 DMZ 轉發至次級路由器 (192.168.1.101)、PPPoE 公網 IP 監控、ISP 80/443 入站封鎖規避、直連設備維護 (如樹莓派 eth0)、Web 管理介面探測，以及受限 Chromium CDP 連線。 | 2026-11-06 |
| [skill-router-miwifi-config](common/skill-router-miwifi-config) | common | server-infrastructure | openwrt, embedded-linux, web | 1.0.1 | 1 | 小米路由器 (MiWiFi / 192.168.31.1) 網路閘道配置與維護技能。涵蓋端口轉發 (Port Forwarding: 8080/8443)、靜態 DHCP 租約綁定、Double NAT 穿透、HTTP ALG 避讓、網關健康度探測，以及受限 Chromium CDP 連線。 | 2026-11-06 |
| [skill-synology-nas-config-ssh](common/skill-synology-nas-config-ssh) | common | server-infrastructure | synology-dsm, linux | 1.0.0 | 1 | 透過 SSH 進行 Synology NAS (DSM) 系統層配置與自動化維護技能。涵蓋 Nginx 反向代理設定 (http.ddns-ssl.conf) 安全編輯、DSM 原生 WebAPI 調用 (DDNS/QuickConnect/ReverseProxy)、Docker 容器生命週期檢測與 Tailscale Funnel 背景運行維護。 | 2026-11-06 |
| [skill-tw-legal-rag](common/skill-tw-legal-rag) | common | legal-research | — | 1.0.0 | 1 | Retrieve real Taiwan court judgments with verifiable citations before answering any question about Taiwan law or case law. Use when the user asks about 台灣/臺灣 judgments, 判決, 法院見解, legal precedents, or wants case support for a legal argument. Wraps the twlegalrag CLI (pack subcommand); answers must cite only citation_ids present in the returned bundle. | 2026-10-25 |
| [skill-theme-cycle-coverage](common/skill-theme-cycle-coverage) | common | finance-analytics | — | 0.2.3 | 1 | Build AI trend coverage, validity, issue register, and inference quality-gate outputs from company canonical cycle data. | 2026-10-25 |
| [skill-institutional-tw-report-research](common/skill-institutional-tw-report-research) | common | finance-strategy | — | 0.1.2 | 1 | Maintain auditable Taiwan listed/OTC institutional research intelligence: broker/advisory reports, ratings, target prices, EPS revisions, investor-conference linkage, consensus, and TWSE/TPEx institutional-flow comparison. | 2026-10-25 |
| [skill-company-reputation-research](common/skill-company-reputation-research) | common | company-research | — | 0.1.1 | 1 | Collect Taiwan and global public jobseeker intelligence for a specified company, including employer reviews, interview/salary transparency, workplace reputation, labor/legal signals, layoffs, and recurring red flags. | 2026-10-25 |
| [skill-document-diagram-design](common/skill-document-diagram-design) | common | document-design | — | 1.4.0 | — | 以 cathrynlavery/diagram-design 的編輯級圖表方法論，產生可嵌入 Docsify、Material for MkDocs、PowerPoint 的圖表，或以 open-slide／mkslides 輸出具互動的簡報；支援從既有 PlantUML/Mermaid 原始碼或圖片匯入語意後，改畫成統一風格的原生 SVG。 | 2026-10-25 |
| [skill-pptx-to-md](common/skill-pptx-to-md) | common | document-conversion | — | 1.0.1 | — | 使用 python-pptx 將 PowerPoint (.pptx) 簡報轉換為 Markdown 格式，保留標題、項目符號、表格與講者備忘稿，並可選擇抽取內嵌圖片。 | 2026-10-25 |
| [skill-document-ppt-design](common/skill-document-ppt-design) | common | document-design | — | 1.0.0 | — | Design and generate editorial-quality PPT/PPTX slide decks as SVG or PPTX, following the design systems from software-ai-life/Awesome-PPT-Design-Skills. Supports 7 house styles: Futuristic Tech Editorial, Japanese Lifestyle Editorial, Washi Paper Soft Glow, Soft 3D Clay, Minimalist Luxury Branding, Modern Illustration Editorial, Japanese Hand-Drawn Editorial. Use for ppt-master workflows, slide deck design, SVG page generation, PPTX export, and PDF-to-PPT transformation. | 2026-10-25 |

最後產生日期：2026-12-06
<!-- SKILLS-TABLE:END -->

## 獨立技能

以下技能在自己的 repo 中獨立維護，不複製到 `common/` 或其他技能資料夾；登錄庫記錄來源與可複製的安裝指令。

新增獨立技能時，將一筆資料加入根目錄的 `standalone-skills.json` 之 `standalone_skills` 清單。填入名稱、版本、說明、分類、來源 repo 與安裝指令；若透過 npm 發布，再填 `npm_url`。技能索引、README 清單與 portal 卡片會由索引更新流程一併產生／載入。

<!-- STANDALONE-SKILLS-TABLE:START -->
| 獨立技能 | 版本 | 說明 | 安裝指令 |
| :--- | :--- | :--- | :--- |
| [@wenchiehlee1020/mcp-cli](https://www.npmjs.com/package/@wenchiehlee1020/mcp-cli) | 0.1.8 | MCP 命令列用戶端：探索已設定伺服器提供的 tools、查看輸入 schema，並透過 stdio、Streamable HTTP 或 HTTP+SSE 呼叫工具。 | `npm i @wenchiehlee1020/mcp-cli` |

<!-- STANDALONE-SKILLS-TABLE:END -->

## 技能版本管理

本登錄庫中的每個技能都必須版本化。版本資訊讓使用者可以比較本地副本與登錄庫版本，並判斷技能是否已過期。

建議版本格式：

```text
MAJOR.MINOR.PATCH
```

版本變更應遵循以下規則：

- `MAJOR`：行為、必要輸入、檔案結構或外部假設有破壞性變更。
- `MINOR`：向後相容的新功能、新工作流程或涵蓋範圍擴充。
- `PATCH`：修正、文字改善、metadata 校正，或不改變預期行為的小型內部更新。

每個技能都應包含可識別以下資訊的 metadata：

- 技能名稱
- 目前版本
- 來源儲存庫或原始出處
- 維護者或負責團隊
- 簡短描述
- 分類，例如 `financial-data`、`financial-accounting`、`financial-forecasting`、`financial-strategy`、`basic`、`analytics` 或 `document`
- 最後更新日期
- 相容性備註，如適用
- 相依技能與版本範圍，如適用

## 建議技能目錄結構

技能應依目標 LLM 分組。每個 LLM 在 `skills/` 底下都有自己的子資料夾，該資料夾中的技能必須遵循該 LLM 的部署規則。

```text
skills/
  <llm-name>/
    <skill-name>/
      SKILL.md
      metadata.json
      README.md
      references/
      scripts/
```

最低必要檔案：

- `SKILL.md`：主要的可重用技能指令。
- `metadata.json`：供版本檢查與更新自動化使用的機器可讀 metadata。

選用檔案：

- `README.md`：供人閱讀的技能使用說明。
- `references/`：支援文件、範例或範本。
- `scripts/`：技能使用的輔助腳本。

`metadata.json` 範例：

```json
{
  "name": "example-skill",
  "version": "1.0.0",
  "source": "https://github.com/example/project",
  "maintainer": "example-team",
  "description": "Reusable instructions for an example workflow.",
  "category": "basic",
  "updated_at": "2026-07-05",
  "dependencies": [
    {
      "name": "base-research-skill",
      "version": ">=1.2.0 <2.0.0"
    },
    {
      "name": "report-format-skill",
      "version": "^1.0.0",
      "optional": true
    }
  ],
  "compatibility": {
    "codex": ">=1.0.0"
  }
}
```

公開安裝方式直接記錄在發佈來源欄位，例如 npm 套件的 `npm_url` 與 `install_command`，或 MCP 服務的連線資訊；沒有公開安裝或連線資訊的技能不會顯示相應操作。

## 技能分類

`category` 用來描述技能的主要用途，與 `group` 不同。`group` 表示技能部署在哪個 LLM 或共用資料夾，例如 `common`、`codex` 或 `claude`；`category` 表示技能本身的功能領域，例如 `financial-data`、`basic`、`analytics` 或 `document`。

財務技能使用四層分類，從底層資料到高階決策逐層組合：

```text
[4. financial-strategy     財務策略]      決策引導，面向未來
          ▲
[3. financial-forecasting  財務預測]      分析展望，面向未來
          ▲
[2. financial-accounting   財務會計]      合規紀錄，面向過去
          ▲
[1. financial-data         財務數據]      原始底層，作為基礎
```

分類應保持單一主分類，讓 README 總表容易掃描。如果技能橫跨多個領域，應選擇其主要輸出所在層級；例如使用財務數據產生決策建議的技能應歸為 `financial-strategy`，其他補充資訊可放在 `tags`。

## 技能相依性與組合

可組合技能應優先拆成邊界清楚的小技能，再由較大的工作流程技能透過 metadata 宣告相依關係。大技能不應複製小技能的完整內容，而應引用已版本化的小技能，讓修正、升級與替換都能沿著相依鏈被追蹤。

相依性規則：

- 小技能應聚焦在單一可重用能力，例如資料擷取、格式轉換、驗證、摘要或報告輸出。
- 大技能應在 `dependencies` 中宣告需要哪些小技能，以及可接受的版本範圍。
- 依賴鏈必須能被工具解析，避免只在 `SKILL.md` 文字中隱性提到其他技能。
- 相依技能有破壞性變更時，依賴它的大技能必須重新驗證，必要時調整自己的版本範圍或增加 `MAJOR` 版本。
- 應避免循環依賴；如果兩個技能互相需要，通常代表邊界需要重新拆分。
- 選用能力應標示為 optional，並在 `SKILL.md` 說明缺少該依賴時的降級行為。

部署或更新工具應解析完整相依鏈，先安裝或更新底層小技能，再安裝依賴它們的大技能。當本地已有某個依賴時，工具應比較版本範圍並避免降級。

## LLM 部署規則

部署依 LLM 專屬資料夾組織。技能應從符合目標 LLM runtime 的資料夾部署，因為不同 LLM 可能期待不同的檔名、metadata 欄位、封裝規則或指令格式。

例如：

```text
skills/
  codex/
    skill-a/
  claude/
    skill-a/
  gemini/
    skill-a/
```

同一個概念上的技能可以存在於多個 LLM 資料夾中，但每份副本都必須有自己的版本與 metadata。如果某個 LLM 專屬版本與共用行為產生差異，應獨立更新該版本號，並在 `metadata.json` 中記錄相容性備註。

部署工具應執行：

1. 選擇目標 LLM 資料夾。
2. 驗證每個技能都符合該 LLM 要求的結構。
3. 在選定的 LLM 資料夾內比較版本。
4. 只安裝或更新與該目標 LLM 相容的技能。

## 更新模型

下游儲存庫應將本儲存庫視為共享技能的唯一可信來源。

使用者可以透過比較本地技能 metadata 與本登錄庫中的 metadata 來檢查更新：

1. 讀取本地技能名稱、版本與相依性。
2. 從本儲存庫取得對應技能的 metadata。
3. 比較版本與相依技能版本範圍。
4. 如果登錄庫版本較新，從本儲存庫取代或合併本地技能。
5. 解析並更新必要的相依技能，確保完整依賴鏈相容。
6. 在使用端儲存庫記錄更新後的版本。

這讓過期技能更容易被發現，也讓各專案能用一致方式更新到最新核准的技能定義。

## 收集規則

新增或更新技能時：

1. 將技能放在正確 LLM 資料夾底下的專屬目錄。
2. 包含 `SKILL.md` 與 `metadata.json`。
3. 使用語意化版本管理。
4. 在 metadata 中保留原始來源或出處。
5. 保持技能在自身內容與已宣告依賴範圍內自包含。
6. 在 metadata 中宣告 `category`，用於索引與 README 分類欄位。
7. 若技能依賴其他技能，在 metadata 中宣告 `dependencies` 與版本範圍。
8. 遵循目標 LLM 資料夾的部署規則。
9. 以增加 `MAJOR` 版本記錄破壞性變更。
10. 從其他儲存庫匯入技能時，避免不相關的格式調整。
11. 確認技能不需要私有儲存庫脈絡也能被閱讀與重用。

## 自動化現況

以下工具已經實作並隨每個技能一起發布（位於各技能資料夾內的 `self_update.py`，由該技能的 `metadata.json` 驅動，無需修改程式碼本身）：

- **版本檢查器 + 更新器**（已完成）：`python self_update.py` 會讀取本地 `metadata.json` 的 `registry` 與 `version`，與登錄庫（GitHub raw）比對版本號；若登錄庫較新，自動下載 `files` 清單中的檔案覆蓋本地副本。
- **反向部署工具**（已完成）：`python self_update.py --deploy-all` 從登錄庫端把最新版本推送到 `metadata.json` 的 `deployments` 清單中所有 `role: consumer` 的下游 repo 副本，並自動 `git add` + `commit` + `push`（`--no-git` 可只複製檔案跳過 git 操作）。
- **部署清單查詢**（已完成）：`python self_update.py --list-deployments` 會列出這個技能已知的所有下游消費 repo 及其版本是否為最新——這正是「哪些 repo 在使用這個技能」的答案來源，但**只有在 `metadata.json` 填了 `deployments` 欄位的技能才查得到**；目前 60 個技能中約 38 個有填此欄位。

尚未實作的部分：

- 依賴解析器：解析技能相依鏈，確認必要的小技能已存在且版本相容。
- 驗證指令：檢查必要檔案與 metadata 欄位是否齊全。
- changelog 產生器：依版本彙整技能更新內容。
- 一個能一次回答「所有技能」而非單一技能的過期/使用狀態彙總指令（目前需逐個技能資料夾執行 `self_update.py --list-deployments`）。

## 狀態

版本檢查、更新與（反向）部署已經上線，且透過各技能的 `deployments` metadata 兼具下游使用情況追蹤。隨著更多技能被收集，依賴解析、驗證與 changelog 產生器等仍會持續演進。

---

## Deck Family

- **UX-Deck** ([Portal](https://wenchiehlee-ux.github.io/UX-Deck/) · [Repo](https://github.com/wenchiehlee-ux/UX-Deck)) — UX resources and presentation.
- **Skill-Deck** ([Portal](https://wenchiehlee.github.io/skills/) · [Repo](https://github.com/wenchiehlee/skills)) — skills and related resources.
- **Analytics-Deck** ([Portal](https://wenchiehlee.github.io/Analytics-Deck/) · [Repo](https://github.com/wenchiehlee/Analytics-Deck)) — telemetry and analytics observability hub across ecosystem endpoints.
- **Pipeline-Deck** ([Portal](https://wenchiehlee.github.io/Pipeline-Deck/) · [Repo](https://github.com/wenchiehlee/Pipeline-Deck)) — pipeline workflows and automation resources.
- **Data-Deck** ([Portal](https://wenchiehlee-money.github.io/biztrends.TW/) · [Repo](https://github.com/wenchiehlee-money/biztrends.TW)) — Taiwan industry cycles, market trends, and data resources.
- **Llm-Deck** ([Portal](https://wenchiehlee.github.io/llm/) · [Repo](https://github.com/wenchiehlee/llm)) — unified LLM client library, multi-provider fallback & smart routing.
- **Docker-Deck** ([Portal](https://wenchiehlee.github.io/dockers/) · [Repo](https://github.com/wenchiehlee/dockers)) — Docker image discovery and usage.
