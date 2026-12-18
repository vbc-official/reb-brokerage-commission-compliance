<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-brokerage-commission-compliance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-brokerage-commission-compliance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '331'
$SkillSlug = 'reb-brokerage-commission-compliance'
$RepoUrl = 'https://github.com/vbc-official/reb-brokerage-commission-compliance.git'

$RequiredInputs = @(
    @{ Field = 'Mô hình kinh doanh'; Detail = 'Sàn giao dịch BĐS phân phối dự án (F1/F2) hay đơn vị môi giới chuyển nhượng, cho thuê thứ cấp.' },
    @{ Field = 'Chứng chỉ hành nghề môi giới'; Detail = 'Số lượng nhân sự có chứng chỉ hành nghề môi giới BĐS còn hiệu lực, thông tin người quản lý điều hành sàn.' },
    @{ Field = 'Cấu trúc phí và điều kiện chi trả'; Detail = 'Tỷ lệ hoa hồng (%), mức thưởng nóng (bonus), mốc kích hoạt thanh toán (ký cọc, ký HĐMB hay giải ngân 30%).' },
    @{ Field = 'Quy trình xác nhận khách hàng'; Detail = 'Phiếu xác nhận dẫn khách (Viewing Form), cơ chế bảo vệ khách hàng (Protection Period) trong 3-6 tháng.' }
)
$Checklist = @(
    'Quy chế hoạt động Sàn giao dịch BĐS chuẩn Luật KDBĐS 2023.',
    'Mẫu Hợp đồng dịch vụ môi giới (độc quyền và không độc quyền) và Hợp đồng liên kết phân phối F1-F2.',
    'Mẫu Phiếu xác nhận dẫn khách (Viewing Confirmation) và Biên bản đối chiếu hoa hồng.',
    'Checklist tuân thủ thuế GTGT/TNCN và thanh toán qua ngân hàng cho bộ phận kế toán.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quy chế sàn giao dịch, môi giới BĐS và hợp đồng hoa hồng hợp lệ'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
