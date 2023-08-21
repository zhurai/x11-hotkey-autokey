# assume 1600x900
# range 1327,34 -> 1420,99
MODE=store.get_global_value("akmode")
STAGEMODE=store.get_global_value("akstagemode")

if MODE==0:
    pass
elif MODE==1:
    if STAGEMODE==0:
        engine.run_script("arknights.stage1.retreat")
    elif STAGEMODE==1:
        engine.run_script("arknights.stage2.retreat")