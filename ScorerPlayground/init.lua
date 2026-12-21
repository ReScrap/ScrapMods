patch_python({ name = "^PCMenu$" }, function(_, _, source)
  local code, menu = source:gsub(
    '%[Scrap%.GetLangStr%("Menu_Credits"%),"Menu%.CreditsMenu"%],',
    [[%0 [Scrap.GetLangStr("Menu_Options_MyMenu"),"MyMenu.MyMenu"],]]
  )

  local patched, reset = code:gsub("def ResetEverything%(id,control%):%s+SInput%.ResetToDefault%(%)", [[%0
	import MyMenu
	MyMenu.ResetToDefault()]])

  if menu ~= 1 or reset ~= 1 then
    print("[ScorerPlayground] Could not patch PCMenu")
    return source
  end

  return patched
end)
