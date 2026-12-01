# 🚑 SatMed Route Dashboard

SatMed is an open-source dashboard prototype that helps visualize urban traffic congestion and detect anomalies, with the goal of supporting ambulance routing decisions in cities like Baku.

🏆 **1st place** at a nationwide competition in Azerbaijan (May 4, 2026), organized by Holon Institute of Technology (HIT) together with Israel Aerospace Industries (IAI), Azercosmos and IDDA, among 120 participants.

## Current features
- Traffic congestion KPIs (average congestion, anomaly count)
- Adjustable anomaly threshold
- Map view with congestion markers (prototype)
- Traffic level chart and anomaly table
- Simple rule-based traffic prediction

## Project status
Early-stage prototype. The map currently uses placeholder coordinates and a CSV dataset (`data.csv`); real-time data and real route optimization are not implemented yet.

## Roadmap
- Real GPS/traffic data integration
- Actual route optimization for emergency vehicles
- Plugin system so contributors can add data sources and city-specific traffic layers
- ML-based traffic prediction

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Contributing
Contributions and ideas are welcome. Open an issue or a pull request.

## License
MIT
