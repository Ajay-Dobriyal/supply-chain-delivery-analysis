# Supply Chain Delivery Analysis

Build a supplier scorecard from synthetic purchase orders and shipments. This project tracks promised versus actual lead time, on-time delivery, defect rates, and freight cost. All records are generated locally and are fictional.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

The script exports shipment-level sample data, supplier scorecards, and a chart under `outputs/`.

## Metrics and caveats
On-time rate uses delivery on or before the promised date. Average delay is calculated only for late shipments. Defect rate is defective units divided by received units. Supplier comparisons should account for order mix, volume, and uncertainty; a scorecard is a starting point for investigation, not an automatic sourcing decision.
