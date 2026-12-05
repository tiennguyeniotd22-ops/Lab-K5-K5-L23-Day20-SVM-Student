# Báo cáo đánh giá pre-label

**Pre-label:** `deliverables/cvat_export/teamA_c03_prelabel_tracks.xml`  
**Bản sau rà soát:** `deliverables/cvat_export/teamA_c03_prelabel_reviewed.xml`

## Kết quả theo track

| Hành động | Số track | Tỷ lệ trên track pre-label |
| --- | --- | --- |
| accept | 31 | 44.9% |
| edit | 19 | 27.5% |
| delete | 19 | 27.5% |

- Track pre-label được rà soát: **69**.
- **Missed:** 10 track mới được người gán thêm vì model bỏ sót; tỷ lệ này tính trên số phần tử mới, không chia cho tổng pre-label.
- Mode trước/sau: `interpolation` / `interpolation`. Công cụ ưu tiên cùng ID, sau đó ghép hình học bằng điểm trung bình trên frame chung. Ngưỡng ghép hiện tại: 0.15.

## Chi tiết track

| ID trước | Lớp | ID sau | Kết quả | Frame trước | Frame sau |
| --- | --- | --- | --- | --- | --- |
| 0 | crosswalk | 0 | accept | 1 | 1 |
| 1 | road_curb | 1 | edit | 20 | 20 |
| 2 | road_curb | 2 | edit | 8 | 8 |
| 3 | road_curb | 3 | accept | 2 | 2 |
| 4 | road_curb | 4 | accept | 1 | 1 |
| 5 | road_curb | 5 | edit | 4 | 3 |
| 6 | traffic_light | 6 | accept | 1 | 1 |
| 7 | traffic_sign | 7 | accept | 2 | 2 |
| 8 | traffic_sign | 8 | accept | 1 | 1 |
| 9 | crosswalk | 9 | accept | 2 | 2 |
| 10 | road_curb | 10 | accept | 6 | 6 |
| 11 | road_curb | 11 | accept | 7 | 7 |
| 12 | road_curb | 12 | accept | 1 | 1 |
| 13 | traffic_sign | 13 | accept | 1 | 1 |
| 14 | traffic_sign | 14 | accept | 1 | 1 |
| 15 | traffic_sign | 15 | accept | 1 | 1 |
| 16 | traffic_sign | 16 | edit | 8 | 8 |
| 17 | traffic_sign | 17 | accept | 1 | 1 |
| 26 | lane | 26 | edit | 1 | 2 |
| 27 | lane | 27 | edit | 5 | 1 |
| 33 | traffic_sign | 33 | edit | 1 | 1 |
| 34 | traffic_sign | 34 | edit | 1 | 1 |
| 36 | traffic_sign | 36 | edit | 1 | 1 |
| 47 | traffic_sign | 47 | edit | 1 | 1 |
| 50 | traffic_sign | 50 | edit | 1 | 1 |
| 51 | traffic_sign | 51 | edit | 1 | 1 |
| 52 | lane | 52 | edit | 1 | 1 |
| 53 | road_curb | 53 | edit | 5 | 2 |
| 54 | traffic_light | 54 | edit | 1 | 1 |
| 55 | traffic_sign | 55 | edit | 1 | 1 |
| 58 | traffic_sign | 58 | edit | 1 | 1 |
| 59 | traffic_sign | 59 | edit | 1 | 1 |
| 19 | road_curb | 18 | edit | 2 | 2 |
| 20 | traffic_sign | 19 | accept | 1 | 1 |
| 21 | road_curb | 20 | accept | 9 | 9 |
| 22 | traffic_sign | 21 | accept | 1 | 1 |
| 24 | traffic_sign | 23 | accept | 1 | 1 |
| 30 | road_curb | 28 | accept | 2 | 2 |
| 31 | road_curb | 29 | accept | 5 | 5 |
| 32 | traffic_light | 30 | accept | 1 | 1 |
| 38 | road_curb | 35 | accept | 1 | 1 |
| 40 | traffic_sign | 37 | accept | 1 | 1 |
| 44 | crosswalk | 38 | accept | 1 | 1 |
| 45 | lane | 39 | accept | 1 | 1 |
| 46 | road_curb | 40 | accept | 2 | 2 |
| 49 | road_curb | 42 | accept | 7 | 7 |
| 56 | crosswalk | 48 | accept | 3 | 3 |
| 57 | lane | 49 | accept | 3 | 3 |
| 64 | road_curb | 56 | accept | 2 | 2 |
| 65 | road_curb | 57 | accept | 1 | 1 |
| 18 | traffic_light | — | delete | 1 | 0 |
| 23 | crosswalk | — | delete | 1 | 0 |
| 25 | traffic_sign | — | delete | 1 | 0 |
| 28 | lane | — | delete | 2 | 0 |
| 29 | lane | — | delete | 1 | 0 |
| 35 | traffic_sign | — | delete | 1 | 0 |
| 37 | lane | — | delete | 3 | 0 |
| 39 | traffic_sign | — | delete | 1 | 0 |
| 41 | crosswalk | — | delete | 1 | 0 |
| 42 | crosswalk | — | delete | 1 | 0 |
| 43 | crosswalk | — | delete | 1 | 0 |
| 48 | lane | — | delete | 6 | 0 |
| 60 | lane | — | delete | 1 | 0 |
| 61 | road_curb | — | delete | 2 | 0 |
| 62 | traffic_light | — | delete | 1 | 0 |
| 63 | traffic_sign | — | delete | 1 | 0 |
| 66 | traffic_sign | — | delete | 1 | 0 |
| 67 | traffic_sign | — | delete | 1 | 0 |
| 68 | traffic_sign | — | delete | 1 | 0 |
| — | crosswalk | 22 | missed | 0 | 1 |
| — | lane | 24 | missed | 0 | 1 |
| — | lane | 25 | missed | 0 | 5 |
| — | traffic_sign | 31 | missed | 0 | 1 |
| — | traffic_sign | 32 | missed | 0 | 1 |
| — | traffic_sign | 41 | missed | 0 | 1 |
| — | traffic_sign | 43 | missed | 0 | 1 |
| — | traffic_sign | 44 | missed | 0 | 1 |
| — | road_curb | 45 | missed | 0 | 5 |
| — | traffic_light | 46 | missed | 0 | 1 |

`accept` nghĩa là hình học, frame và thuộc tính giữ nguyên; `edit` nghĩa là có thay đổi. Với ID khác nhau, so sánh dựa trên độ chồng lấp hình học, vì vậy hãy kiểm tra thủ công nếu đối tượng bị vẽ lại hoàn toàn.
