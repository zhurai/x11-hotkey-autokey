# 0 = Farming
# 1 = Stage

x=store.get_global_value("akmode")
if x==0:
    store.set_global_value("akmode",1)
    dialog.info_dialog("akmode","1")
elif x==1:
    store.set_global_value("akmode",0)
    dialog.info_dialog("akmode","0")
else:
    store.set_global_value("akmode",0)
    dialog.info_dialog("akmode","0")
    
