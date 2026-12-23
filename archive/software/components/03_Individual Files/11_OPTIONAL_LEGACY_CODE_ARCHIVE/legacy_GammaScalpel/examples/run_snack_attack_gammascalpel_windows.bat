@echo off
python scripts\praycg_gammascalpel_v1_0.py ^
  "EXAMPLE_recording.xdf" ^
  --events-json "EXAMPLE_events.json" ^
  --cue-json "cue_schedule_v1_6H.json" ^
  --out "SnackAttackRun1_GammaScalpel_v1_0_Analysis"
pause
