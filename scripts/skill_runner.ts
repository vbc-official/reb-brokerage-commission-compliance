import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
