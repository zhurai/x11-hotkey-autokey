STAGEMODE=store.get_global_value("akstagemode")
MODE=store.get_global_value("akmode")

if STAGEMODE is None:
    store.set_global_value("akstagemode",0)
if MODE is None:
    store.set_global_value("akmode",0)
    
#payload='"akmode='' "akstagemode="'+str(STAGEMODE)
payload='akmod='+str(MODE)+' '+'akstagemode='+str(STAGEMODE)
system.exec_command('notify-send "autokey-arknights" "'+payload+'"')
