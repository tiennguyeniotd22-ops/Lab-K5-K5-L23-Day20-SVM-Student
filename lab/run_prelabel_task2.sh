#!/usr/bin/env bash
# Chạy pipeline pre-label (Task 2) trên 1 clip riêng (mặc định: c03 — giao lộ có đèn)
# Sử dụng môi trường GPU và các model đã cài sẵn trên server teamA.
#
# Cách dùng:
#   bash lab/run_prelabel_task2.sh
# Hoặc tùy biến biến môi trường:
#   CLIP_ID=c03 SOURCE_TASK_ID=4 NEW_TASK_NAME=task2_prelabel_c03 bash lab/run_prelabel_task2.sh

set -euo pipefail

VENV_PYTHON="${VENV_PYTHON:-/opt/teamA-prelabel/venv/bin/python}"
CLIP_ID="${CLIP_ID:-c03}"
SOURCE_TASK_ID="${SOURCE_TASK_ID:-4}"
NEW_TASK_NAME="${NEW_TASK_NAME:-task2_teamA_${CLIP_ID}_prelabel_pilot}"

IMAGES_ROOT="${IMAGES_ROOT:-/home/django/data/data}"
INPUT_DIR="${INPUT_DIR:-${IMAGES_ROOT}/${SOURCE_TASK_ID}/raw}"
OUTPUT_ROOT="${OUTPUT_ROOT:-/home/django/data/prelabel_runs/teamA/task2_${CLIP_ID}}"

MAPILLARY_MODEL_DIR="${MAPILLARY_MODEL_DIR:-/opt/teamA-prelabel/models/mask2former-mapillary}"
MAPILLARY_REVISION="${MAPILLARY_REVISION:-4772b6bf101d91f2534c106dc524d906aeb3c68a}"

YOLOP_REPO="${YOLOP_REPO:-/opt/teamA-prelabel/models/YOLOP}"
YOLOP_WEIGHTS="${YOLOP_WEIGHTS:-${YOLOP_REPO}/weights/End-to-end.pth}"
YOLOP_COMMIT="${YOLOP_COMMIT:-8d8f68df318c71f01d6f813c024df646c7d1978f}"

DEVICE="${DEVICE:-auto}"
TASK_FOLDER="01_${CLIP_ID}"

echo "=== [1/3] Chạy Mask2Former (Mapillary Vistas) trên ${INPUT_DIR} ==="
"${VENV_PYTHON}" -m lab.prelabel_mapillary \
  --input-dir "${INPUT_DIR}" \
  --output-dir "${OUTPUT_ROOT}/mapillary/${TASK_FOLDER}" \
  --model-dir "${MAPILLARY_MODEL_DIR}" \
  --model-revision "${MAPILLARY_REVISION}" \
  --task-id "${SOURCE_TASK_ID}" \
  --task-name "${NEW_TASK_NAME}" \
  --device "${DEVICE}"

echo "=== [2/3] Chạy YOLOP lane-line head trên ${INPUT_DIR} ==="
"${VENV_PYTHON}" -m lab.prelabel_yolop \
  --input-dir "${INPUT_DIR}" \
  --output-dir "${OUTPUT_ROOT}/yolop" \
  --model-repo "${YOLOP_REPO}" \
  --weights "${YOLOP_WEIGHTS}" \
  --model-commit "${YOLOP_COMMIT}" \
  --device "${DEVICE}"

echo "=== [3/3] Lọc ensemble lane (min-support=0.25, distance=6 px) ==="
"${VENV_PYTHON}" -m lab.prelabel_ensemble \
  --primary-root "${OUTPUT_ROOT}/mapillary" \
  --yolop-mask-root "${OUTPUT_ROOT}/yolop" \
  --images-root "${IMAGES_ROOT}" \
  --output-root "${OUTPUT_ROOT}/ensemble" \
  --task-folder "${TASK_FOLDER}" \
  --min-support 0.25 \
  --distance-px 6.0 \
  --yolop-commit "${YOLOP_COMMIT}"

PRELABEL_IMAGE_XML="${OUTPUT_ROOT}/ensemble/${TASK_FOLDER}/annotations.xml"
PRELABEL_TRACK_XML="${OUTPUT_ROOT}/ensemble/${TASK_FOLDER}/annotations_tracks.xml"

echo "=== [4/4] Liên kết shape theo frame thành track (CVAT for video 1.1) ==="
"${VENV_PYTHON}" -m lab.shapes_to_tracks \
  "${PRELABEL_IMAGE_XML}" \
  "${PRELABEL_TRACK_XML}" \
  --task-id "${SOURCE_TASK_ID}" \
  --task-name "${NEW_TASK_NAME}" \
  --match-score 0.20 \
  --line-tolerance 12.0 \
  --max-gap 2

echo ""
echo "Hoàn tất pre-label dạng track cho clip ${CLIP_ID}!"
echo "  - File XML dạng track (CVAT for video 1.1): ${PRELABEL_TRACK_XML}"
echo "  - File XML dạng ảnh gốc (tham khảo):        ${PRELABEL_IMAGE_XML}"
echo "  - Preview grid:                             ${OUTPUT_ROOT}/ensemble/${TASK_FOLDER}/preview_grid.jpg"
echo ""
echo "Các bước tiếp theo theo Task 2 (Lab_Day_20.html):"
echo "  1. Trên CVAT, tạo 1 task mới '${NEW_TASK_NAME}' từ clip ${CLIP_ID} (đủ 5 nhãn và thuộc tính chuẩn)."
echo "  2. Upload Annotations -> CVAT 1.1 bằng file track: ${PRELABEL_TRACK_XML}"
echo "  3. Reviewer kiểm tra tối thiểu 10 track đầu, sửa trực tiếp trên CVAT rồi Export (CVAT for video 1.1) thành reviewed_${CLIP_ID}.xml."
echo "  4. Tính tỷ lệ giữ / sửa / xoá / bỏ sót theo track:"
echo "     python3 -m lab.prelabel_acceptance \"${PRELABEL_TRACK_XML}\" reviewed_${CLIP_ID}.xml --output deliverables/prelabel_acceptance_${CLIP_ID}.md"
