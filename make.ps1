param(
    [Parameter(Position = 0)]
    [ValidateSet("selftest", "help")]
    [string]$Target = "help"
)

$ErrorActionPreference = "Stop"
if ($Target -eq "selftest") {
    python -m lab.selftest
    exit $LASTEXITCODE
}

python -m lab.iaa_video --help
python -m lab.prelabel_acceptance --help
python -m lab.check_tracks --help
python -m lab.check_dataset --help
python -m lab.gold_compare --help
python -m lab.make_clips --help
