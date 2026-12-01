#requires -Version 7.0
param([string]$GameDir = $env:GameDir, [string]$ProfileDir = $env:ProfileDir)

$ErrorActionPreference = 'Stop'
if (!$GameDir -or !$ProfileDir) { throw 'Select GameDir and ProfileDir before checking native hooks.' }
Add-Type -Path (Join-Path $ProfileDir 'BepInEx/core/Mono.Cecil.dll')
$native = [Mono.Cecil.AssemblyDefinition]::ReadAssembly(
    (Join-Path $GameDir 'Super Fantasy Kingdom_Data/Managed/Assembly-CSharp.dll'))
$module = $native.MainModule

function Require-Method([string]$Type, [string]$Name, [string]$Return,
    [string[]]$Parameters = @()) {
    $found = @($module.GetType($Type).Methods | Where-Object {
        $_.Name -ceq $Name -and $_.ReturnType.FullName -ceq $Return -and
        (($_.Parameters | ForEach-Object { $_.ParameterType.FullName }) -join ',') -ceq ($Parameters -join ',')
    })
    if ($found.Count -ne 1) { throw "Expected one native signature for $Type.$Name." }
    return $found[0]
}

function Require-Calls($Method, [string[]]$Calls) {
    $i = 0
    foreach ($instruction in $Method.Body.Instructions) {
        if ($instruction.Operand -is [Mono.Cecil.MethodReference] -and
            $instruction.Operand.FullName.Contains($Calls[$i])) {
            $i++
            if ($i -eq $Calls.Count) { return }
        }
    }
    throw "Missing or reordered call to $($Calls[$i]) in $($Method.FullName)."
}

try {
    $g = 'SuperFantasyKingdom'
    $b = "$g.Buildings"
    $q = 'System.Collections.Generic.List`1<System.Int32>'
    $supportedBuilds = @(
        [guid]'da6b1cd7-6dac-4d65-8647-db23f22f811b'
        [guid]'6b060820-5c8c-4893-ac35-475e7ac6a355'
    )
    if ($module.Mvid -notin $supportedBuilds) { throw "Unsupported game MVID: $($module.Mvid)" }
    $board = $module.GetType("$g.ResourceType").Fields | Where-Object Name -ceq 'Board'
    if ($board.Constant -ne 3) { throw 'Unexpected native Board ID.' }
    $raceData = Require-Method "$g.RaceManager" 'GetResourceData' "$g.ResourceData" @("$g.ResourceType")
    if ($raceData.Body.Instructions.Operand.Name -cnotcontains 'resourceBoard') { throw 'Race board data changed.' }
    $title = Require-Method "$g.ResourceManager" 'GetResourcesTitle' 'System.String' @("$g.ResourceType",'System.Int32')
    Require-Calls $title @('RaceManager::GetResourceData','LocalizedString::GetLocalizedString')

    $debit = Require-Method "$g.ResourceStorage" 'TakeResourcePacket' "$g.ResourcePacket" @('System.Int32','System.Boolean')
    Require-Calls $debit @('::GetResourcePacket','::GetResourceType','::GetAmount','::RemoveResourcePacket')
    $baseStock = Require-Method "$g.CityManager" 'TriggerCityEvent' 'System.Void' @("$g.CityEvent",'System.Boolean')
    Require-Calls $baseStock @('::DoubleAllStorageSpace','::DoubleAllStorageSpace','::DoubleAllStorageSpace')

    $multiplier = Require-Method "$b.BuildingVein" 'GetWorkTimeMultiplier' 'System.Single'
    Require-Calls $multiplier @('::GetWorkTimeMultiplier','::GetGenerationBuildingMultiplier')
    $job = Require-Method "$g.Jobs.JobVein" 'GetDuration' 'System.Single'
    Require-Calls $job @('::GetTimer','::GetWorkTimeMultiplier')
    Require-Calls (Require-Method "$b.BuildingVein" 'Begin' 'System.Void') @('::GetTimer','::GetWorkTimeMultiplier')
    Require-Calls (Require-Method "$b.BuildingVein" 'Init' 'System.Void' @('System.Boolean')) @('::Init','::TriggerWorkerChange')
    Require-Calls (Require-Method "$g.Clickable.RepairableBuilding" 'Callback' 'System.Void') @('::SpendResource','CityManager::Build')
    $pool = "$b.BuildingVeinGenerateMorning"
    $morning = Require-Method $pool 'OnMorningStart' 'System.Void' @('System.Int32')
    Require-Calls $morning @('::IsUpgraded','::GenerateResource','::RegisterCarryJob','::GetAmount')
    Require-Calls (Require-Method $pool 'Start' 'System.Void') @('::add_OnMorningStart')
    Require-Calls (Require-Method $pool 'OnDestroy' 'System.Void') @('::remove_OnMorningStart')
    Require-Calls (Require-Method $pool 'Upgrade' 'System.Void' @('System.Int32','System.Boolean')) @('BuildingVein::Upgrade','Building::Upgrade')
    $target = $module.GetType("$b.BuildingVein").Fields | Where-Object Name -ceq 'm_Target'
    if ($target.FieldType.FullName -cne "$b.BuildingCity") { throw 'Native link target changed.' }
    Require-Calls (Require-Method "$b.BuildingGeneratingg" 'GetGenerationDuration' 'System.Single') @('::GetUpgradeAmount','::GetWorkTimeMultiplier')

    $queue = Require-Method "$b.BuildingCity" 'GetQueue' $q
    if (($queue.Body.Instructions.OpCode.Code -join ',') -ne 'Ldnull,Ret') { throw 'Native vein queue changed.' }
    Require-Calls (Require-Method "$b.BuildingResource" 'SetQueue' 'System.Void' @($q)) @('::ChangeSprite')
    Require-Calls (Require-Method "$g.GameDataManager" 'SaveBuildings' 'System.Void' @("$g.GameData")) @('::GetUpgradeAmount','::GetQueue')
    Require-Calls (Require-Method "$g.GameDataManager" 'LoadBuildings' 'System.Void' @("$g.GameData")) @('CityManager::Build','Building::Upgrade','BuildingCity::SetQueue')
    Require-Calls (Require-Method "$g.GameDataManager" 'GenerateGameData' "$g.GameData") @('::SaveBuildings','::ToJson','::GenerateHash')
    Require-Calls (Require-Method "$g.GameDataManager" 'Save' 'System.Void') @('::GenerateGameData','SaveManager::Save(System.String,System.String,System.Boolean)')
    Require-Calls (Require-Method "$g.SaveManager" 'Save' 'System.Void' @('System.String','System.String','System.Boolean')) @('::GetFilePath','System.IO.File::Move','::WriteToFile')
    Require-Calls (Require-Method "$g.Tavern.TavernSaveManager" 'Save' 'System.Void') @('::ToJson','::GenerateHash','SaveManager::Save(System.String,System.String,System.Boolean)')
    Require-Calls (Require-Method "$g.Tavern.TavernSaveManager" 'Load' 'System.Void') @('::LoadGameData','::GenerateHash')
    Require-Calls (Require-Method "$g.TitleScreen.TitleScreenManager" 'AfterContinueDelay' 'System.Void') @('MainManager::ContinueGame')
    Require-Calls (Require-Method 'MainManager' 'ContinueGame' 'System.Void') @('::LoadGameData','::LoadNewScene')

    $overlay = Require-Method "$g.UI.UIOverlayVariable" 'Generate' 'System.Void' @(
        "$b.Building", 'System.Collections.Generic.List`1<SuperFantasyKingdom.UI.UIBuildingOverlayElement>', 'System.String')
    Require-Calls $overlay @('::Clean','UIBuildingOverlayElement::Draw')
    $accept = Require-Method "$g.UI.UIOverlayMessage" 'SetAccept' 'UnityEngine.UI.Button' @(
        "$g.ResourceAmount", 'UnityEngine.Events.UnityAction', 'System.Boolean')
    Require-Calls $accept @('::RemoveAllListeners','::AddListener','::GetResourceIcon','::SetGameObjectToSelect')
    Write-Output 'PASS: installed resource, repair, production, native save/backup and Continue, and overlay bindings.'
} finally {
    $native.Dispose()
}
