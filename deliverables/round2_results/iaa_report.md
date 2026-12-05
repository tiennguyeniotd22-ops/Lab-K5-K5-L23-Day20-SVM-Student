# IAA Round 2 — so sánh v0 → v1

Ngưỡng 0.50; giữ nguyên baseline v0; flicker là số chuỗi nghi vấn trên file A.

| Clip | Chỉ số | v0 | v1 |
|---|---|---|---|
| c02 | Micro F1 | 0.679 | 0.947 |
| c02 | Lệch polyline | 7.28 px | 5.36 px |
| c02 | Cohen κ | lane.color: N/A, lane.style: N/A | lane.color: 1.000, lane.pattern: 1.000, lane.style: 1.000, road_curb.type: 1.000 |
| c02 | ID switch | 0 | 0 |
| c02 | Flicker | N/A | 0 |
| c08 | Micro F1 | 0.200 | 1.000 |
| c08 | Lệch polyline | N/A | 0.63 px |
| c08 | Cohen κ | traffic_light.color: N/A | road_curb.type: 1.000, traffic_light.color: 1.000, traffic_sign.group: 1.000 |
| c08 | ID switch | 0 | 0 |
| c08 | Flicker | N/A | 0 |
