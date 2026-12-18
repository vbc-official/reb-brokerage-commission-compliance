#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="331"
SKILL_SLUG="reb-brokerage-commission-compliance"
REPO_URL="https://github.com/vbc-official/reb-brokerage-commission-compliance.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Mô hình kinh doanh" "Sàn giao dịch BĐS phân phối dự án (F1/F2) hay đơn vị môi giới chuyển nhượng, cho thuê thứ cấp."
  printf '  - %s: %s\n' "Chứng chỉ hành nghề môi giới" "Số lượng nhân sự có chứng chỉ hành nghề môi giới BĐS còn hiệu lực, thông tin người quản lý điều hành sàn."
  printf '  - %s: %s\n' "Cấu trúc phí và điều kiện chi trả" "Tỷ lệ hoa hồng (%), mức thưởng nóng (bonus), mốc kích hoạt thanh toán (ký cọc, ký HĐMB hay giải ngân 30%)."
  printf '  - %s: %s\n' "Quy trình xác nhận khách hàng" "Phiếu xác nhận dẫn khách (Viewing Form), cơ chế bảo vệ khách hàng (Protection Period) trong 3-6 tháng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Quy chế hoạt động Sàn giao dịch BĐS chuẩn Luật KDBĐS 2023."
  printf '%s\n' "2. [ ] Mẫu Hợp đồng dịch vụ môi giới (độc quyền và không độc quyền) và Hợp đồng liên kết phân phối F1-F2."
  printf '%s\n' "3. [ ] Mẫu Phiếu xác nhận dẫn khách (Viewing Confirmation) và Biên bản đối chiếu hoa hồng."
  printf '%s\n' "4. [ ] Checklist tuân thủ thuế GTGT/TNCN và thanh toán qua ngân hàng cho bộ phận kế toán."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
