### Repository structure:
northriver-pasteurization-monitor/
├── .gitignore                  # Esclude __pycache__, .pytest_cache, .venv, .env
├── README.md                   # Panoramica progetto e comando unico di avvio (OR-01)
├── requirements.txt            # Dipendenze con versioni fissate (streamlit, requests, pytest, ecc.)
├── config/
│   └── default_rules.json      # Soglie di default, parametri Hold (N) e timeout Tstale (OR-02)
├── docs/                       # Artefatti di progetto e documentazione operativa
│   ├── srs.md                  # Software Requirements Specification (v1 / v2)
│   ├── operational_guide.md    # Guida avvio, configurazione, recovery e limiti MVP (OR-04 / OR-08)
│   └── traceability_matrix.md  # Matrice di tracciabilità requisiti -> test -> evidenze
├── src/                        # Codice sorgente applicativo (separato dalla UI)
│   ├── __init__.py
│   ├── models.py               # Data contract: SensorReading, AlertRule, AlertRecord (BR-06)
│   ├── sse_client.py           # Connessione SSE read-only, validazione payload, Tstale e reconnect
│   ├── rule_engine.py          # Logica pura di valutazione state-aware, persistenza e deduplicazione
│   └── state_manager.py        # Ponte tra st.session_state, rule_engine e storico sessione
├── ui/                         # Componenti interfaccia Streamlit (divisi per developer)
│   ├── __init__.py
│   ├── telemetry_panel.py      # Header stato connessione, batch_id, state e metriche live
│   ├── active_alerts_panel.py  # Alert attivi raggruppati per severità, cap a 10 e pulsante Ack
│   ├── rules_sidebar.py        # Form no-code per creare, modificare e resettare le regole
│   └── history_tab.py          # Log storico sessione filtrabile (ed eventuale export CSV)
├── tests/                      # Suite di test automatici (eseguibile con pytest)
│   ├── __init__.py
│   ├── test_sse_parser.py      # Test payload malformati, campi nulli, gap event_id e Tstale
│   ├── test_rule_engine.py     # Test singole spike vs N campioni, Hold priority, deduplicazione/recovery
│   └── test_integration.py     # Test end-to-end su batch simulati (es. endpoint /replay)
└── app.py                      # Entry point Streamlit: assembla layout, loop di refresh e moduli ui/[cite: 16, 17, 19, 20, 21, 22, 23]
