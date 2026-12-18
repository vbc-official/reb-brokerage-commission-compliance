#!/usr/bin/env python3
"""Python runner and input validator for reb-brokerage-commission-compliance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "331",
  "slug": "reb-brokerage-commission-compliance",
  "title": "Quy chế sàn giao dịch, môi giới BĐS và hợp đồng hoa hồng hợp lệ",
  "description": "Thiết lập quy chế hoạt động sàn giao dịch bất động sản, điều kiện hành nghề môi giới cá nhân và soạn thảo hợp đồng dịch vụ môi giới, phiếu xác nhận khách hàng, hợp đồng chia sẻ hoa hồng tuân thủ Luật KDBĐS 2023.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Mô hình kinh doanh",
      "detail": "Sàn giao dịch BĐS phân phối dự án (F1/F2) hay đơn vị môi giới chuyển nhượng, cho thuê thứ cấp."
    },
    {
      "field": "Chứng chỉ hành nghề môi giới",
      "detail": "Số lượng nhân sự có chứng chỉ hành nghề môi giới BĐS còn hiệu lực, thông tin người quản lý điều hành sàn."
    },
    {
      "field": "Cấu trúc phí và điều kiện chi trả",
      "detail": "Tỷ lệ hoa hồng (%), mức thưởng nóng (bonus), mốc kích hoạt thanh toán (ký cọc, ký HĐMB hay giải ngân 30%)."
    },
    {
      "field": "Quy trình xác nhận khách hàng",
      "detail": "Phiếu xác nhận dẫn khách (Viewing Form), cơ chế bảo vệ khách hàng (Protection Period) trong 3-6 tháng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện pháp lý của Sàn giao dịch và Cá nhân môi giới",
      "actions": [
        "Đảm bảo cá nhân môi giới phải có chứng chỉ hành nghề và phải hành nghề trong một doanh nghiệp kinh doanh dịch vụ sàn giao dịch BĐS hoặc doanh nghiệp kinh doanh dịch vụ môi giới BĐS (không được hành nghề tự do độc lập như trước).",
        "Kiểm tra điều kiện thành lập sàn: có quy chế hoạt động, tên, địa chỉ ổn định, người quản lý điều hành có chứng chỉ và đăng ký hoạt động với cơ quan quản lý nhà nước."
      ]
    },
    {
      "stepTitle": "Soạn thảo Quy chế hoạt động sàn và quy trình phòng chống rửa tiền",
      "actions": [
        "Ban hành Quy chế hoạt động của sàn bao gồm quy trình tiếp nhận sản phẩm, kiểm tra pháp lý BĐS trước khi đưa lên sàn, công khai thông tin và lưu trữ hồ sơ giao dịch.",
        "Thiết lập quy trình nhận biết khách hàng (KYC) và báo cáo giao dịch đáng ngờ theo Luật Phòng, chống rửa tiền."
      ]
    },
    {
      "stepTitle": "Soạn Hợp đồng dịch vụ môi giới và Phiếu xác nhận dẫn khách",
      "actions": [
        "Quy định rõ phạm vi công việc môi giới, thời hạn độc quyền (nếu có), tỷ lệ hoa hồng, thời hạn thanh toán và điều kiện cắt cầu.",
        "Thiết kế Phiếu xác nhận dẫn khách có chữ ký bên mua/thuê và bên bán/cho thuê (hoặc xác nhận qua tin nhắn/email định danh) kèm thời hạn bảo lưu khách hàng."
      ]
    },
    {
      "stepTitle": "Thiết lập cơ chế chi trả hoa hồng và tuân thủ thuế",
      "actions": [
        "Quy định thanh toán thù lao, hoa hồng môi giới BĐS phải thực hiện bằng chuyển khoản qua ngân hàng theo quy định Luật KDBĐS 2023.",
        "Thực hiện xuất hóa đơn GTGT (10%) giữa các doanh nghiệp/sàn; hoặc khấu trừ thuế TNCN 10% tại nguồn trước khi chi trả hoa hồng cho cộng tác viên/nhân viên môi giới cá nhân."
      ]
    },
    {
      "stepTitle": "Lưu trữ hồ sơ giao dịch và giải quyết tranh chấp hoa hồng",
      "actions": [
        "Lưu giữ hợp đồng môi giới, phiếu dẫn khách, biên bản đối chiếu công nợ và chứng từ chuyển khoản tối thiểu 5 năm.",
        "Thiết lập quy trình đối chiếu chốt giao dịch (Deal Closing Checklist) trước khi giải ngân thưởng nóng."
      ]
    }
  ],
  "rules": [
    "Từ 01/08/2024 (Luật KDBĐS 2023): Cá nhân hành nghề môi giới BĐS không được hành nghề tự do mà bắt buộc phải thuộc một doanh nghiệp dịch vụ môi giới hoặc sàn giao dịch BĐS.",
    "Doanh nghiệp kinh doanh dịch vụ môi giới BĐS phải có tối thiểu 01 cá nhân có chứng chỉ hành nghề môi giới BĐS.",
    "Thanh toán thù lao, hoa hồng môi giới BĐS từ chủ đầu tư hoặc khách hàng cho doanh nghiệp môi giới bắt buộc thực hiện qua chuyển khoản ngân hàng."
  ],
  "pitfalls": [
    "Ký hợp đồng môi giới với cá nhân không có chứng chỉ hành nghề hoặc không thông qua pháp nhân sàn/công ty môi giới, dẫn đến hợp đồng có nguy cơ vô hiệu và chi phí bị loại khi quyết toán thuế.",
    "Không có Phiếu xác nhận dẫn khách hoặc điều khoản bảo vệ khách hàng sau khi hết hạn hợp đồng môi giới, khiến khách và chủ nhà tự giao dịch để trốn phí.",
    "Chi trả hoa hồng bằng tiền mặt hoặc không khấu trừ 10% thuế TNCN đối với cộng tác viên bán hàng vãng lai."
  ],
  "checklist": [
    "Quy chế hoạt động Sàn giao dịch BĐS chuẩn Luật KDBĐS 2023.",
    "Mẫu Hợp đồng dịch vụ môi giới (độc quyền và không độc quyền) và Hợp đồng liên kết phân phối F1-F2.",
    "Mẫu Phiếu xác nhận dẫn khách (Viewing Confirmation) và Biên bản đối chiếu hoa hồng.",
    "Checklist tuân thủ thuế GTGT/TNCN và thanh toán qua ngân hàng cho bộ phận kế toán."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
