from core import init, get_setting, scan
init()
scan(get_setting("categories", ["Oyun", "Eğlence"]))
