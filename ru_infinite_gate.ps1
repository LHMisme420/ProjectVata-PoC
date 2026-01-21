function RU-LineageVerify {
    param([string]$OrigCode,[string]$HumanizedCode,[string]$OrigHash)

    function RecurseHash {
        param([string]$Code,[string]$PrevHash=$null,[int]$Depth=0)
        if($Depth -gt 5){return $false,"Cycle detected"}
        $hash = (Get-FileHash -InputStream ([IO.MemoryStream]::new([char[]]$Code)) -Algorithm SHA256).Hash.ToUpper()
        if($PrevHash -and $hash -ne $PrevHash){return $false,"Drift in chain"}
        return $true,$hash
    }

    $origOk,$origComputed = RecurseHash -Code $OrigCode
    if(-not $origOk -or $origComputed -ne $OrigHash){return $false,"Orig lineage failed"}

    $humanOk,$finalHash = RecurseHash -Code $HumanizedCode -PrevHash $OrigHash
    return $humanOk,$finalHash
}

function RU-DriftDetect {
    param([string]$OrigCode,[string]$HumanizedCode,[double]$Threshold=0.85)
    $o = $OrigCode -split "`n"
    $h = $HumanizedCode -split "`n"
    $ratio = (Compare-Object $o $h | Measure-Object).Count -eq 0 ? 1.0 : 1 - ((Compare-Object $o $h).Count / [math]::Max($o.Count,$h.Count))
    return ($ratio -ge $Threshold),"Drift ratio: $($ratio.ToString('N2'))"
}

function RU-EthicsGate {
    param([int]$SoulScore,[string]$HumanizedCode)
    if($SoulScore -lt 70){return $false,"Soul too low - soulless code rejected"}
    if($HumanizedCode -match '\d{3}-\d{2}-\d{4}'){return $false,"Ethics violation: SSN detected"}
    return $true,"Verified: Ethical & Souled"
}
