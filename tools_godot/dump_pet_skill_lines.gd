extends SceneTree
func _init():
	var db := ContentDB.new(); db.load_all()
	var out := {}
	for id in db.skills:
		if not str(id).begins_with("p_"): continue
		var d := {}
		for l in ["zh_TW", "en", "ja", "ko"]:
			Loc.lang = l
			d[l] = SkillInfo.line(db.skills[id])
		out[id] = d
	var f := FileAccess.open("/tmp/pet_skill_lines.json", FileAccess.WRITE); f.store_string(JSON.stringify(out, " ")); f.close(); quit()
