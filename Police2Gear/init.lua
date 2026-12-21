patch_python({ name = "^Police$" }, function(_, _, source)
	local code, action = source:gsub('SAct%.SetCls%("ActionPress","!PoliceActionPress"%)', [[import Mod_police2gear
	Mod_police2gear.Init()]])

	local patched, cleanup = code:gsub("def OnFreeResources%(%):", [[%0
	import Mod_police2gear
	Mod_police2gear.StopGearCamera()]])

	if action ~= 1 or cleanup ~= 1 then
		print("[Police2Gear] Could not patch Police")
		return source
	end

	return patched
end)
