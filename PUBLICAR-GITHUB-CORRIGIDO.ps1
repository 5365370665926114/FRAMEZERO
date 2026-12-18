param([string]$Name = "FRAMEZERO")
$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")
function CheckExit($message) { if ($LASTEXITCODE -ne 0) { throw $message } }
foreach ($cmd in @("git", "gh")) {
  if (!(Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "Instale $cmd antes de continuar." }
}
Write-Host "O repositorio sera PUBLICO, incluindo os 4 MP4. Confirme direitos de republicacao."
if ((Read-Host "Digite PUBLICAR para continuar") -cne "PUBLICAR") { Write-Host "Cancelado."; exit 0 }
gh auth status
if ($LASTEXITCODE -ne 0) { gh auth login --hostname github.com --git-protocol https --web; CheckExit "Autenticacao falhou" }
gh auth setup-git
CheckExit "Falha ao configurar autenticacao do Git"
$owner = gh api user --jq .login
CheckExit "Falha ao verificar conta"
# Consulta a lista em vez de pedir detalhes de um repo inexistente (GraphQL
# retorna erro nesse caso, que o PowerShell pode converter em excecao fatal).
$repoListRaw = gh repo list "$owner" --limit 1000 --json name
CheckExit "Nao foi possivel listar os repositorios da conta $owner"
$repoList = @($repoListRaw | ConvertFrom-Json)
if (@($repoList | Where-Object { $_.name -eq $Name }).Count -gt 0) {
  throw "O repositorio $owner/$Name ja existe. Nada sera sobrescrito."
}
if (!(Test-Path ".git")) { git init -b main; CheckExit "Falha git init" }
$branch = git branch --show-current
if ($branch -ne "main") { throw "A branch local precisa ser main (atual: $branch)." }
$remote = git remote
if ($remote) { throw "Este projeto ja tem um remoto. Nao sera alterado automaticamente." }
$videos = @(Get-ChildItem references/videos -Filter *.mp4)
if ($videos.Count -ne 4) { throw "Esperados quatro videos originais." }
foreach ($v in $videos) { if ($v.Length -ge 100MB) { throw "Arquivo acima do limite GitHub: $($v.Name)." } }
git add --all
CheckExit "Falha git add"
git diff --cached --quiet
if ($LASTEXITCODE -eq 1) { git commit -m "Initial FRAMEZERO studio and reference corpus"; CheckExit "Falha commit; configure git user.name/user.email" }
elseif ($LASTEXITCODE -ne 0) { throw "Falha git diff" }
gh repo create "$owner/$Name" --public --source=. --remote=origin --push --description "FRAMEZERO - cinematic motion design studio for Claude Code"
CheckExit "Falha na criacao/envio. Confira gh repo view antes de tentar novamente."
gh repo view "$owner/$Name" --json url,visibility,defaultBranchRef
CheckExit "Falha ao verificar repositorio"
git ls-remote --heads origin main
CheckExit "Falha na verificacao remota"
Write-Host "Publicado. Confira tambem a pasta references/videos no GitHub."
